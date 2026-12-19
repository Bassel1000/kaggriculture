import json
import os
import sys
import copy
import pathlib
import importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import kaggle_environments
import build.main_v62 as v62
from rivals.kernels import c95_main as c95

src = open("rivals/build_submission.py", encoding="utf-8").read()

# Modify _herd_overlay in template to also convert unsellable MILK sells into WOOL sells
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
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL" and o[1] == "MILK":
            m_have = max(0, int(_get(shed, "MILK", 0) or 0))
            w_have = max(0, int(_get(shed, "WOOL", 0) or 0))
            q = max(0, int(o[2]))
            if m_have < q and w_have > 0:
                if m_have > 0:
                    out_mkt.append(["SELL", "MILK", m_have])
                w_sell = min(w_have, q - m_have)
                if w_sell > 0:
                    out_mkt.append(["SELL", "WOOL", w_sell])
                continue
        out_mkt.append(list(o))
    action["market"] = out_mkt[:10]'''

assert old_herd_overlay in src
src = src.replace(old_herd_overlay, new_herd_overlay)

import base64, zlib
actions = json.load(open("rivals/schedules/stanislav_cow.json"))
raw = json.dumps(actions, separators=(",", ":")).encode("utf-8")
payload = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
wrapper_base = src.split('WRAPPER = \'\'\'', 1)[1].split("'''\n\nwrapper", 1)[0]
wrapper_base = wrapper_base.replace("@@PAYLOAD@@", payload)

def build_agent(cow_keep):
    w = wrapper_base.replace("_HERD_OVERLAY = False", "_HERD_OVERLAY = True")
    w = w.replace("_COW_KEEP = 4", f"_COW_KEEP = {cow_keep}")
    path = f"build/_test_keep_{cow_keep}.py"
    with open(path, "w", encoding="utf-8") as f:
        f.write(w)
    spec = importlib.util.spec_from_file_location(f"keep_{cow_keep}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

print("Building agents with COW_KEEP = 7, 8, 9...")
ag_7 = build_agent(7)
ag_8 = build_agent(8)
ag_9 = build_agent(9)

# Test against v62 on seed 0 (where v62 mirror milk crashes)
for name, ag in [("KEEP_7", ag_7), ("KEEP_8", ag_8), ("KEEP_9", ag_9)]:
    for s in (0, 1):
        for swap in (False, True):
            p0, p1 = (v62.agent, ag) if swap else (ag, v62.agent)
            env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": s, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
            env.run([p0, p1])
            r_ag = env.steps[-1][1 if swap else 0].reward or 0
            r_v62 = env.steps[-1][0 if swap else 1].reward or 0
            diff = r_ag - r_v62
            seat_str = f"s{s} ({'seat 1' if swap else 'seat 0'})"
            print(f"{name} vs v62 on {seat_str}: {name}=${r_ag:,.0f} | v62=${r_v62:,.0f} | diff={diff:+,.0f}")
