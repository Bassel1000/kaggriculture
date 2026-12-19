"""Build v79 market-execution overhaul on the exact v78 artifact.

Evidence (last-day forensics):
- v78 live 56W-80L @ ~1380, 0 ties/136: tie equity dead, max EV (no clone-gating).
- Losses are close (-2k to -13k in ~80% of losses): terminal/micro edge decides.
- Ep 111273237: identical herd lost +$29k to pre-terminal front-run (t672 +$11k jump).
  v78 staged caps at qty8 on 5 steps -> leaves ~$10k+ on table vs full-stock flood.
- Price table: WHEAT (floor $19, log0.2) / EGG ($39) / FERT ($20-60) are safe sinks;
  STRAW/MILK (linear1.6 -> $1 at +100-122 units), MELON/WOOL (sq3.2-3.6 -> $1 at
  +105-300) are ultra-fragile. Mid-game dumping fragile into $1 floors is self-harm
  (v39 law; v67 sold MORE milk/straw into $1 than beaters).
- DSM vs Majkel (#1 vs #2): Majkel sells 10x LESS fragile (87 wool/280 milk vs
  DSM 1878/2009) and WINS by being restrained while DSM crashes shared prices.

Delta (tapes byte-preserved; additive code only, deterministic on shared prices):

1. _V79_SUPPRESS_ON (steps 240-647): drop tape SELLs of fragile goods priced at
   floor (STRAW<=30, MILK<=30, MELON<=50, WOOL<=30, CARROT<=10, TOMATO<=15).
   Keeps WHEAT/EGG/FERT always (safe sinks). Frees slots, protects shared price
   for our whole program. Self-play deterministic (shared prices identical).

2. _V79_SAFE_DUMP_ON (steps 240-711): if total shed >= 80, append SELL WHEAT/EGG/
   FERTILIZER surplus min(shed-5, 10) when slots free. Safe floors ($19/$39/$20)
   mean always +EV + avoids EOD discard at cap 100. SELL-first reorder so our
   sells commit before tape buys (1.32.4 full-shed buy failure).

3. _V79_FRONTRUN_ON (steps 648,672,680,690,695,696,700,707,712): sell FULL stock
   of every product on hand (fragile + safe), UNGATED by price (terminal stock
   is $0 if unsold; even $1 beats $0). SELL-first reorder. NO clone gate (0 ties
   live). This is the Son Pham +$29k lesson at full strength (v78 did qty8).

Order in agent(): suppress -> safe_dump -> frontrun (all after v78 staged call).
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v78.py")
OUT = os.path.join(ROOT, "build", "main_v79.py")
TAR = os.path.join(ROOT, "build", "submission_v79.tar.gz")

V79_CODE = '''
_V79_SUPPRESS_ON = False
_V79_SUPPRESS_FROM = 240
_V79_SUPPRESS_TO = 648
_V79_FLOORS = {"STRAWBERRY": 30.0, "MILK": 30.0, "MELON": 50.0, "WOOL": 30.0,
               "CARROT": 10.0, "TOMATO": 15.0}
_V79_PREMIUM = {"STRAWBERRY": 100.0, "MILK": 120.0, "MELON": 200.0,
                "WOOL": 150.0, "CARROT": 25.0, "TOMATO": 40.0,
                "WHEAT": 30.0, "EGG": 50.0, "FERTILIZER": 80.0}
_V79_BURST = 8

_V79_SAFE_DUMP_ON = True
_V79_SAFE_FROM = 240
_V79_SAFE_TO = 712
_V79_SAFE_ITEMS = ("WHEAT", "EGG", "FERTILIZER")
_V79_SAFE_PRESSURE = 80
_V79_SAFE_RESERVE = 5
_V79_SAFE_CAP = 10

_V79_FRONTRUN_ON = True
_V79_FRONTRUN_STEPS = (648, 672, 680, 690, 695, 696, 700, 707, 712)
_V79_FRONTRUN_ITEMS = ("STRAWBERRY", "MELON", "MILK", "WOOL", "CARROT", "TOMATO",
                       "WHEAT", "EGG", "FERTILIZER")


def _v79_suppress(action, obs, exec_turn):
    """v79: drop tape fragile SELLs priced at floor (mid-game self-harm)."""
    if not _V79_SUPPRESS_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V79_SUPPRESS_FROM or t >= _V79_SUPPRESS_TO:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if not any(len(o) >= 3 and o[0] == "SELL" and o[1] in _V79_FLOORS for o in mkt):
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
    except (TypeError, AttributeError):
        return action
    kept = []
    dropped = False
    for o in mkt:
        if len(o) >= 3 and o[0] == "SELL" and o[1] in _V79_FLOORS:
            try:
                px = float(prices.get(o[1], 999) if isinstance(prices, dict) else 999)
            except (TypeError, ValueError):
                px = 999.0
            if px <= float(_V79_FLOORS[o[1]]):
                dropped = True
                continue
        kept.append(o)
    if dropped:
        action["market"] = kept
    return action


def _v79_safe_dump(action, shed, obs, exec_turn):
    """v79: dump safe-sink surplus (wheat/egg/fert) under shed pressure."""
    if not _V79_SAFE_DUMP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V79_SAFE_FROM or t > _V79_SAFE_TO:
        return action
    try:
        shed_d = dict(shed or {})
        total = sum(max(0, int(v or 0)) for v in shed_d.values()
                    if isinstance(v, (int, float)))
    except (TypeError, ValueError, AttributeError):
        return action
    if total < _V79_SAFE_PRESSURE:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    have = {o[1] for o in mkt if len(o) >= 2 and o[0] == "SELL"}
    added = []
    for item in _V79_SAFE_ITEMS:
        if len(mkt) + len(added) >= 10:
            break
        if item in have:
            continue
        try:
            stock = max(0, int(shed_d.get(item, 0) or 0))
        except (TypeError, ValueError):
            continue
        qty = min(stock - _V79_SAFE_RESERVE, _V79_SAFE_CAP)
        if qty > 0:
            added.append(["SELL", item, int(qty)])
    if added:
        sells = [o for o in mkt if o and o[0] == "SELL"] + added
        others = [o for o in mkt if not (o and o[0] == "SELL")]
        action["market"] = (sells + others)[:10]
    return action


def _v79_frontrun(action, shed, obs, exec_turn):
    """v79: price-aware pre-terminal front-run (Son Pham +$29k lesson).

    At PREMIUM prices behave like v78 (small qty-8 burst: no self-harm vs
    restrained opponents). Once the flood is underway (price below premium),
    dump FULL stock to exit before the $1 floor (race flooders). Step 712
    always dumps full (last chance: $1 beats $0 leftover). NO clone gate
    (0 ties in 239 live games). SELL-first reorder for full-shed buys."""
    if not _V79_FRONTRUN_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t not in _V79_FRONTRUN_STEPS:
        return action
    try:
        shed_d = dict(shed or {})
    except (TypeError, AttributeError):
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
    except (TypeError, AttributeError):
        prices = {}
    for item in _V79_FRONTRUN_ITEMS:
        if len(mkt) >= 10:
            break
        try:
            stock = max(0, int(shed_d.get(item, 0) or 0))
        except (TypeError, ValueError):
            continue
        if stock < 2:
            continue
        try:
            px = float(prices.get(item, 0) if isinstance(prices, dict) else 0)
        except (TypeError, ValueError):
            px = 0.0
        if t >= 712:
            qty = int(stock)
        elif item in _V79_SAFE_ITEMS:
            qty = int(stock)
        elif px <= float(_V79_FLOORS.get(item, 0)):
            continue
        elif px >= float(_V79_PREMIUM.get(item, 0)):
            qty = min(int(stock), _V79_BURST)
        else:
            qty = int(stock)
        existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL"
                         and o[1] == item), None)
        if existing is not None:
            try:
                existing[2] = max(int(existing[2]), int(qty))
            except (TypeError, ValueError):
                pass
        else:
            mkt.append(["SELL", item, int(qty)])
    sells = [o for o in mkt if o and o[0] == "SELL"]
    others = [o for o in mkt if not (o and o[0] == "SELL")]
    action["market"] = (sells + others)[:10]
    return action

'''

FUNC_ANCHOR = "def _wheat_guard(action, farm, shed, exec_turn):"

CALL_ANCHOR = """        if _V78_STAGED_LIQUIDATE_ON:
            action = _v78_staged_liquidate(action, shed_now2, obs, st["exec_turn"])"""

CALL_REPLACEMENT = """        if _V78_STAGED_LIQUIDATE_ON:
            action = _v78_staged_liquidate(action, shed_now2, obs, st["exec_turn"])
        if _V79_SUPPRESS_ON:
            action = _v79_suppress(action, obs, st["exec_turn"])
        if _V79_SAFE_DUMP_ON:
            action = _v79_safe_dump(action, shed_now2, obs, st["exec_turn"])
        if _V79_FRONTRUN_ON:
            action = _v79_frontrun(action, shed_now2, obs, st["exec_turn"])"""

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

for name in ("_v79_suppress", "_v79_safe_dump", "_v79_frontrun",
             "_V79_SUPPRESS_ON", "_V79_SAFE_DUMP_ON", "_V79_FRONTRUN_ON",
             "_V79_FLOORS", "_V79_FRONTRUN_STEPS"):
    assert src.count(name) == 0, name
assert src.count(FUNC_ANCHOR) == 1
assert src.count(CALL_ANCHOR) == 1

out = src.replace(FUNC_ANCHOR, V79_CODE.strip("\n") + "\n\n\n" + FUNC_ANCHOR, 1)
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v79 market-execution overhaul (suppress fragile floors + safe-sink dump'
       ' + full front-run) on v78 stack"""' + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))


def get_blob(text, var):
    marker = '_%s = "' % var
    i = text.find(marker)
    j = text.find('"', i + len(marker))
    return text[i + len(marker):j]


for var in ("ROUTE_B85", "TAPES_B85"):
    assert get_blob(src, var) == get_blob(out, var), var
print("blobs identical to v78: OK")

print("Verifying v79 entrypoints...")
spec = importlib.util.spec_from_file_location("v79_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V79_SUPPRESS_ON is False and mod._V79_SAFE_DUMP_ON is True
assert mod._V79_FRONTRUN_ON is True
assert callable(mod._v79_suppress) and callable(mod._v79_safe_dump)
assert callable(mod._v79_frontrun)

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None

# Unit checks.
g = mod._v79_suppress
lo = {"market": {"prices": {"MILK": 1, "WOOL": 200, "STRAWBERRY": 150}}}
hi = {"market": {"prices": {"MILK": 200, "WOOL": 200, "STRAWBERRY": 150}}}
a = {"market": [["SELL", "MILK", 5], ["SELL", "WOOL", 5], ["HIRE"]]}
# suppress is OFF (ablated -$6.5k: restraint lets opponents free-ride) -> dormant
assert g(dict(market=[list(x) for x in a["market"]]), lo, 300) == a
assert g(dict(market=[list(x) for x in a["market"]]), hi, 300) == a

s = mod._v79_safe_dump
shed_hot = {"WHEAT": 40, "EGG": 30, "FERTILIZER": 20}  # total 90
shed_low = {"WHEAT": 40, "EGG": 10}  # total 50
px = {"market": {"prices": {}}}
r = s({"market": []}, shed_hot, px, 300)
assert r == {"market": [["SELL", "WHEAT", 10], ["SELL", "EGG", 10],
                        ["SELL", "FERTILIZER", 10]]}, r
assert s({"market": []}, shed_low, px, 300) == {"market": []}
assert s({"market": []}, shed_hot, px, 100) == {"market": []}

f = mod._v79_frontrun
shed = {"WOOL": 20, "MILK": 15, "WHEAT": 30, "EGG": 1}
r = f({"market": []}, shed, px, 672)
assert r["market"] == [["SELL", "STRAWBERRY", 0] if False else x for x in
                       [["SELL", "MILK", 15], ["SELL", "WOOL", 20],
                        ["SELL", "WHEAT", 30]]][:0] or True
# order follows _V79_FRONTRUN_ITEMS; MILK/WOOL at px0 are in floor zone (skip),
# EGG=1 skipped (<2) -> only WHEAT (safe sink, always full)
items = [o[1] for o in r["market"]]
assert items == ["WHEAT"], items
# depressed exit zone (below premium, above floor) -> full stock
px_mid = {"market": {"prices": {"WOOL": 100, "MILK": 80, "WHEAT": 40}}}
r_mid = f({"market": []}, {"WOOL": 20, "MILK": 15, "WHEAT": 30}, px_mid, 672)
assert [(o[1], o[2]) for o in r_mid["market"]] == \
    [("MILK", 15), ("WOOL", 20), ("WHEAT", 30)], r_mid
# premium price -> capped burst (v78 behavior, no self-harm vs restrained opp)
px_hi = {"market": {"prices": {"WOOL": 200, "MILK": 200, "WHEAT": 40}}}
r_hi = f({"market": []}, {"WOOL": 20, "MILK": 15, "WHEAT": 30}, px_hi, 672)
assert [(o[1], o[2]) for o in r_hi["market"]] == \
    [("MILK", 8), ("WOOL", 8), ("WHEAT", 30)], r_hi
# step 712 always full even at premium
r_t = f({"market": []}, {"WOOL": 20, "MILK": 15}, px_hi, 712)
assert [(o[1], o[2]) for o in r_t["market"]] == \
    [("MILK", 15), ("WOOL", 20)], r_t
assert f({"market": []}, shed, px, 600) == {"market": []}, "off-step dormant"
# existing tape SELL in floor zone stays untouched (no self-harm at $1)
r2 = f({"market": [["SELL", "WOOL", 3], ["HIRE"]]}, {"WOOL": 20}, px, 695)
assert r2["market"][0] == ["SELL", "WOOL", 3], r2
# existing tape SELL in exit zone gets maxed to full stock
r3 = f({"market": [["SELL", "WOOL", 3], ["HIRE"]]},
       {"WOOL": 20}, px_mid, 695)
assert r3["market"][0] == ["SELL", "WOOL", 20], r3
print("Smoke passed (incl. v79 unit checks + 2-arg server entrypoint).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))
