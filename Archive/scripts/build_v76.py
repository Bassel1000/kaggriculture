"""Build v76 crash-feed-hardened portfolio on the exact v75 artifact.

Delta ON TOP of build/main_v75.py (tapes byte-preserved; additive code only):

1. Negative-EV cow feed skip (port of v67, adapted to v75 wrapper layout):
   New runtime wrapper `_v76_skip_neg_ev_cow_feed`, called in `agent()`
   right after the `_wheat_guard` call. Window `384 <= exec_turn < 712`.
   On deep-glut prices (mid: milk <= $6 & wheat >= $35; late, exec>=672:
   milk <= $30 & wheat >= $25) replaces `FEED` with `PASS` on COW tiles
   only (sheep stay fed -- wool is premium on crash boards). Escape-proof:
   skips only if tile `consecutive_unfed < 1` (2 unfed days = escape).
   Saves ~$45 wheat per skipped feeding for ~$1 of forgone milk.
   Mirror-safe: deterministic function of own tiles + shared prices, so
   self-play fires identically on both sides.
2. Generalized thin-seed guard: v75 `_d1hire_guard` only matched idx 20
   (`BUY_SEED WHEAT 2`). All 11 tapes also carry `BUY_SEED WHEAT 1` at
   idx 19 ahead of the same day-1 hires (idx 24). v76 matches idx {19,20}
   with a single `BUY_SEED WHEAT q (1<=q<=2)` market and the same
   projected-EOD <$2 hire-reserve logic. Same blast radius (dormant on
   healthy boards), same mirror purity.

Also packages build/submission_v76.tar.gz (main.py arcname) + smoke test.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v75.py")
OUT = os.path.join(ROOT, "build", "main_v76.py")
TAR = os.path.join(ROOT, "build", "submission_v76.tar.gz")

FEEDSKIP_CODE = '''
_V76_FEEDSKIP_ON = False   # v76: CUT after ablation (see below). Code kept
# for future experiments. ABLATION 2026-09-19 (16g v76-feedonly vs v75):
# feed skip fired on seeds 0,2,4,5,6,7 and lost ALL 12 non-tie games
# (-$13..-$853, seat-symmetric) while hire-gen alone tied 16/16 $0.
# Hypothesis: endogenous prices (v68b lesson) -- our milk-supply cut props
# up milk for the still-feeding opponent. v67's +$907 does not transfer
# to the plan-0 economy. DO NOT re-enable without overturning evidence.
_V76_FEEDSKIP_START = 384  # d16: 11-cow wheat burn starts compounding
_V76_FEEDSKIP_END = 712    # terminal phase handles the rest


def _v76_skip_neg_ev_cow_feed(action, obs, farm, exec_turn):
    """v76: skip negative-EV cow feeding on deep-glut boards (escape-proof).

    1 wheat/day/cow -> ~1.1 milk/day. When milk is crashed ($1) and wheat is
    at ceiling ($40-50), each feeding burns ~$45 of wheat for ~$1 of milk.
    Skipping every other day halves that burn. The consecutive_unfed < 1
    guard guarantees animals are never unfed twice running (2 = escape).
    Sheep are never gated (wool is premium on exactly these boards).
    Identity unless in-window AND glut prices AND op is FEED on a COW tile
    with unfed < 1. Mirror-safe: pure function of own state + shared px."""
    if not _V76_FEEDSKIP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if not (_V76_FEEDSKIP_START <= t < _V76_FEEDSKIP_END):
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        milk_px = float(prices.get("MILK", 999) if isinstance(prices, dict) else 999)
        wheat_px = float(prices.get("WHEAT", 0) if isinstance(prices, dict) else 0)
    except (TypeError, ValueError, AttributeError):
        return action
    is_mid_glut = (t < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (t >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if not (is_mid_glut or is_late_neg_ev):
        return action

    def gate(op, pos):
        if not isinstance(op, list) or not op or op[0] != "FEED":
            return op
        tile = _tile_at(farm, pos)
        if not isinstance(tile, dict) or tile.get("animal") != "COW":
            return op
        try:
            unfed = int(tile.get("consecutive_unfed", 0) or 0)
        except (TypeError, ValueError):
            unfed = 0
        if unfed >= 1:
            return op
        return ["PASS"]

    try:
        f_pos = _get(farm, "farmer", None) or [4, 4]
        action["farmer"] = gate(list(action.get("farmer") or ["PASS"]), f_pos)
        hands_act = [list(h or ["PASS"]) for h in (action.get("hands") or [])]
        hands_pos = list(_get(farm, "hands", []) or [])
        for i, h_act in enumerate(hands_act):
            if i < len(hands_pos):
                hands_act[i] = gate(h_act, hands_pos[i])
        action["hands"] = hands_act
    except Exception:
        pass
    return action

'''

OLD_GUARD_CONSTS = """_D1HIRE_ON = True       # v75 day-1 hire rescue (dormant unless thin cash)
_D1HIRE_IDX = 20        # schedule index of last day-0 seed buy (live step 21)
_D1HIRE_SEED = 10       # nominal wheat-seed price (partial-fill unit)
_D1HIRE_RESERVE = 2     # day-1 EOD cash needed for all 3 hires ($1 lands 1)"""

NEW_GUARD_CONSTS = """_D1HIRE_ON = True       # v75 day-1 hire rescue (dormant unless thin cash)
_D1HIRE_IDX = 20        # schedule index of last day-0 seed buy (live step 21)
_D1HIRE_IDXS = (19, 20)  # v76: idx 19 carries BUY_SEED WHEAT 1 pre-hires too
_D1HIRE_SEED = 10       # nominal wheat-seed price (partial-fill unit)
_D1HIRE_RESERVE = 2     # day-1 EOD cash needed for all 3 hires ($1 lands 1)"""

OLD_GUARD_BODY = '''    if not _D1HIRE_ON or int(idx) != int(_D1HIRE_IDX):
        return action
    mkt = action.get("market") or []
    if mkt != [["BUY_SEED", "WHEAT", 2]]:
        return action
    try:
        money = float((farm or {}).get("money", 0) or 0)
    except (TypeError, ValueError):
        return action
    spend = 0
    if money >= 2 * _D1HIRE_SEED:
        spend = 2 * _D1HIRE_SEED
    elif money >= _D1HIRE_SEED:
        spend = _D1HIRE_SEED
    if money - spend >= _D1HIRE_RESERVE:
        return action
    if money < _D1HIRE_RESERVE and spend == 0:
        return action  # nothing affordable; skipping changes nothing
    action["market"] = []
    return action'''

NEW_GUARD_BODY = '''    if not _D1HIRE_ON or int(idx) not in _D1HIRE_IDXS:
        return action
    mkt = action.get("market") or []
    if len(mkt) != 1 or not isinstance(mkt[0], list) or len(mkt[0]) < 3:
        return action
    if mkt[0][0] != "BUY_SEED" or mkt[0][1] != "WHEAT":
        return action
    try:
        qty = max(1, int(mkt[0][2]))
    except (TypeError, ValueError):
        return action
    if qty > 2:
        return action
    try:
        money = float((farm or {}).get("money", 0) or 0)
    except (TypeError, ValueError):
        return action
    afford = min(qty, int(money // _D1HIRE_SEED))
    spend = afford * _D1HIRE_SEED
    if money - spend >= _D1HIRE_RESERVE:
        return action
    if money < _D1HIRE_RESERVE and spend == 0:
        return action  # nothing affordable; skipping changes nothing
    action["market"] = []
    return action'''

FUNC_ANCHOR = "def _wheat_guard(action, farm, shed, exec_turn):"

CALL_ANCHOR = """            action = _wheat_guard(action, farm, shed_now2, st["exec_turn"])
        if _X_ON:"""
CALL_REPLACEMENT = """            action = _wheat_guard(action, farm, shed_now2, st["exec_turn"])
        if _V76_FEEDSKIP_ON:
            action = _v76_skip_neg_ev_cow_feed(action, obs, farm, st["exec_turn"])
        if _X_ON:"""

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

# v67 lesson: zero new collisions with stan core / wrapper names.
for name in ("_v76_skip_neg_ev_cow_feed", "_V76_FEEDSKIP_ON",
             "_V76_FEEDSKIP_START", "_V76_FEEDSKIP_END", "_D1HIRE_IDXS"):
    assert src.count(name) == 0, name
assert src.count(FUNC_ANCHOR) == 1
assert src.count(CALL_ANCHOR) == 1
assert src.count(OLD_GUARD_CONSTS) == 1
assert src.count(OLD_GUARD_BODY) == 1

out = src.replace(FUNC_ANCHOR, FEEDSKIP_CODE.strip("\n") + "\n\n\n" + FUNC_ANCHOR, 1)
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)
out = out.replace(OLD_GUARD_CONSTS, NEW_GUARD_CONSTS, 1)
out = out.replace(OLD_GUARD_BODY, NEW_GUARD_BODY, 1)

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v76 crash-feed portfolio (neg-EV cow feed skip + thin-seed guard) '
       'on v75 stack"""' + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

# Tapes must be byte-identical to v75 (guards are code-only).
import base64
import json
import zlib


def get_blob(text, var):
    marker = '_%s = "' % var
    i = text.find(marker)
    j = text.find('"', i + len(marker))
    return text[i + len(marker):j]


for var in ("ROUTE_B85", "TAPES_B85"):
    assert get_blob(src, var) == get_blob(out, var), var
print("blobs identical to v75: OK")

print("Verifying v76 entrypoints...")
spec = importlib.util.spec_from_file_location("v76_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V76_FEEDSKIP_ON is False and mod._D1HIRE_IDXS == (19, 20)
assert callable(mod._v76_skip_neg_ev_cow_feed)  # kept dormant, ablation-cut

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

# Guard unit checks (pure functions).
g = mod._d1hire_guard
W2 = {"market": [["BUY_SEED", "WHEAT", 2]]}
W1 = {"market": [["BUY_SEED", "WHEAT", 1]]}
assert g(dict(W2), {"money": 11}, 20) == {"market": []}      # v75 thin case
assert g(dict(W1), {"money": 11}, 19) == {"market": []}      # v76 idx-19 thin
assert g(dict(W1), {"money": 21}, 19) == dict(W1)              # qty1 healthy: EOD 11
assert g(dict(W1), {"money": 12}, 19) == dict(W1)            # EOD 2 exact
assert g(dict(W2), {"money": 46}, 20) == dict(W2)            # healthy
assert g(dict(W2), {"money": 5}, 21) == dict(W2)             # wrong idx
assert g({"market": [["HIRE"]]}, {"money": 0}, 20) == {"market": [["HIRE"]]}
assert g({"market": [["BUY_SEED", "WHEAT", 3]]}, {"money": 11}, 20) == \
    {"market": [["BUY_SEED", "WHEAT", 3]]}                    # qty guard

f = mod._v76_skip_neg_ev_cow_feed
mod._V76_FEEDSKIP_ON = True  # exercise dormant code path only; restored below
cow_farm = {"farmer": [0, 0],
            "hands": [[1, 0]],
            "tiles": [[{"animal": "COW", "consecutive_unfed": 0},
                       {"animal": "COW", "consecutive_unfed": 1}]]}
px_glut = {"market": {"prices": {"MILK": 1, "WHEAT": 44}}}
px_norm = {"market": {"prices": {"MILK": 100, "WHEAT": 20}}}
a = {"farmer": ["FEED"], "hands": [["FEED"]], "market": []}
r = f({"farmer": ["FEED"], "hands": [["FEED"]], "market": []},
      px_glut, cow_farm, 400)
assert r["farmer"] == ["PASS"] and r["hands"] == [["FEED"]], r  # unfed0 skip, unfed1 keep
r = f({"farmer": ["FEED"], "hands": [["FEED"]], "market": []},
      px_norm, cow_farm, 400)
assert r["farmer"] == ["FEED"], r                                 # no glut: identity
r = f({"farmer": ["FEED"], "hands": [["FEED"]], "market": []},
      px_glut, cow_farm, 100)
assert r["farmer"] == ["FEED"], r                                 # off-window: identity
sheep_farm = {"farmer": [0, 0], "hands": [],
              "tiles": [[{"animal": "SHEEP", "consecutive_unfed": 0}]]}
r = f({"farmer": ["FEED"], "hands": [], "market": []},
      px_glut, sheep_farm, 400)
assert r["farmer"] == ["FEED"], r                                 # sheep never gated
r = f({"farmer": ["FEED"], "hands": [["FEED"]], "market": []},
      {"market": {"prices": {"MILK": 20, "WHEAT": 30}}}, cow_farm, 700)
assert r["farmer"] == ["PASS"], r                                 # late gate fires
mod._V76_FEEDSKIP_ON = False  # restore ship state: CUT per ablation
print("Smoke passed (incl. guard unit checks + 2-arg server entrypoint).")

print(f"Packaging {TAR}...")
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print(f"OK {TAR} ({os.path.getsize(TAR):,} bytes)")
