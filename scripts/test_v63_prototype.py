import json
import os
import sys
import copy
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "rivals"))

import kaggle_environments
import importlib.util

# 1. Build prototype Stanislav with:
#    - Adaptive herd overlay: if opp_cows >= 2 or milk < 110, cap cows at 4 and convert to sheep
#    - Wool sell synchronization: when herd overlay is active, convert unsellable MILK sells into WOOL sells
#    - Feed guard: top up feed only near dusk if needed, never buy wheat if milk is collapsed
#    - Day labor expansion: _X_ON = True, hiring crew of 2 on day 10+
# 2. Layer v61 terminal stack:
#    - 712 harvest-first flush
#    - 714/715 fragile front-run
#    - Dollar impact sorting
#    - Low-EV fertilizer suppression

import rivals.ab_test as ab

# Let's inspect rivals/build_submission.py
src = open("rivals/build_submission.py", encoding="utf-8").read()

# Let's see how _herd_overlay is defined and modify it to also convert MILK sales to WOOL sales!
old_herd_overlay = '''def _herd_overlay(action, st, farm, shed, exec_turn, priv):
    """Retarget the frozen 8C/4S animal program toward 4C/8S using LIVE state:
    obs shed + per-unit inventories are ground truth, so buy->pickup->place
    chains can never desync. Also rescales milk/wool sale programs to the live
    herd so all production clears the shed."""
    n_cow, n_sheep = _count_animals(farm)
    shed_cow = max(0, int(_get(shed, "COW", 0) or 0))
    shed_sheep = max(0, int(_get(shed, "SHEEP", 0) or 0))

    # ---- market: convert surplus scheduled COW buys into SHEEP ----
    room_for_cows = max(0, _COW_KEEP - (n_cow + shed_cow))
    out_mkt = []
    for o in action["market"]:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "COW":
            q = max(0, int(o[2]))
            keep = min(q, room_for_cows)
            conv = q - keep
            room_for_cows -= keep
            if keep > 0:
                out_mkt.append(["BUY_ANIMAL", "COW", keep])
            if conv > 0:
                out_mkt.append(["BUY_ANIMAL", "SHEEP", conv])
            continue
        out_mkt.append(list(o))
    action["market"] = out_mkt[:10]'''

new_herd_overlay = '''def _herd_overlay(action, st, farm, shed, exec_turn, priv):
    n_cow, n_sheep = _count_animals(farm)
    shed_cow = max(0, int(_get(shed, "COW", 0) or 0))
    shed_sheep = max(0, int(_get(shed, "SHEEP", 0) or 0))

    # ---- market: convert surplus scheduled COW buys into SHEEP ----
    room_for_cows = max(0, _COW_KEEP - (n_cow + shed_cow))
    out_mkt = []
    for o in action["market"]:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "COW":
            q = max(0, int(o[2]))
            keep = min(q, room_for_cows)
            conv = q - keep
            room_for_cows -= keep
            if keep > 0:
                out_mkt.append(["BUY_ANIMAL", "COW", keep])
            if conv > 0:
                out_mkt.append(["BUY_ANIMAL", "SHEEP", conv])
            continue
        # Also convert unsellable scheduled MILK sells into WOOL sells if shed has surplus wool
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL" and o[1] == "MILK":
            m_have = max(0, int(_get(shed, "MILK", 0) or 0))
            w_have = max(0, int(_get(shed, "WOOL", 0) or 0))
            q = max(0, int(o[2]))
            if m_have < q and w_have > 0:
                # Sell whatever milk we have, and convert remainder to wool
                if m_have > 0:
                    out_mkt.append(["SELL", "MILK", m_have])
                wool_sell = min(w_have, q - m_have)
                if wool_sell > 0:
                    out_mkt.append(["SELL", "WOOL", wool_sell])
                continue
        out_mkt.append(list(o))
    action["market"] = out_mkt[:10]'''

assert old_herd_overlay in src, "Failed to match old_herd_overlay"
src = src.replace(old_herd_overlay, new_herd_overlay)

# Write to temp builder and test
with open("build/_test_builder.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Updated _herd_overlay with wool sell conversion!")

# Now build the prototype agent
proto_path = "build/_proto_stan.py"
# We build using the modified template, enabling _HERD_OVERLAY and _COW_KEEP=4
actions = json.load(open("rivals/schedules/stanislav_cow.json"))
import base64, zlib
raw = json.dumps(actions, separators=(",", ":")).encode("utf-8")
payload = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
wrapper = src.split('WRAPPER = \'\'\'', 1)[1].split("'''\n\nwrapper", 1)[0]
wrapper = wrapper.replace("@@PAYLOAD@@", payload)
wrapper = wrapper.replace("_HERD_OVERLAY = False", "_HERD_OVERLAY = True")

with open(proto_path, "w", encoding="utf-8") as f:
    f.write(wrapper)

spec = importlib.util.spec_from_file_location("proto_stan", proto_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

import build.main_v62 as v62

# Test on Seed 0 (where milk crashed to $37k in v62 mirror)
env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
env.run([v62.agent, mod.agent])
r0 = env.steps[-1][0].reward or 0
r1 = env.steps[-1][1].reward or 0
print(f"Seed 0: v62 (11 cows) = ${r0:,.0f} vs Proto (4 cows + wool swap) = ${r1:,.0f} (Diff: {r1 - r0:+,.0f})")

# Test on Seed 1
env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 1, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
env.run([v62.agent, mod.agent])
r0 = env.steps[-1][0].reward or 0
r1 = env.steps[-1][1].reward or 0
print(f"Seed 1: v62 (11 cows) = ${r0:,.0f} vs Proto (4 cows + wool swap) = ${r1:,.0f} (Diff: {r1 - r0:+,.0f})")
