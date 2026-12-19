"""Build v77 wool-pressure portfolio on the exact v76 artifact.

Delta ON TOP of build/main_v76.py (tapes byte-preserved; additive code only):

- Wool-pressure dump `_v77_wool_dump` (code-only, mirror-safe):
  Live v76 forensics (EPs 110991867 -$25k, 110964554 -$20k, 111136133 -$8.5k,
  110971216 -$18k mirror): on sustained-wool boards (WOOL $200-250) we hold
  8-23 WOOL into the $93->$1 crash while sheep-heavy beaters (19S/17S vs our
  12S/11S) dump early. Gap opens t360-t696, terminal wool $1 kills our shed.
  Local seeds 2/3/6/7 reproduce wool-high boards (seed2 $236-243 sustained).
  Wrapper: when exec_turn >= 240 (d10+, herd built) AND wool_px >= 100
  (premium only; dormant on $1-wool boards) AND shed wool >= 6 AND total shed
  >= 55 (pressure; _X-proven thresholds) AND free market slot, append
  SELL WOOL min(wool-2, 8) (reserve 2, small burst to limit price impact).
  SELLs add cash (never squeeze capital orders). Pure function of own shed +
  shared prices -> identical fire in self-play (mirror-safe).
  Dormancy: healthy/low-wool boards (seeds 0/1/4/5 local) never meet
  pressure+price gate -> bit-identical actions.

Also packages build/submission_v77.tar.gz (main.py arcname) + smoke test.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v76.py")
OUT = os.path.join(ROOT, "build", "main_v77.py")
TAR = os.path.join(ROOT, "build", "submission_v77.tar.gz")

WOOLDUMP_CODE = '''
_V77_WOOLDUMP_ON = True    # v77 surplus outlet (wool + strawberry)
_V77_WOOL_MIN_PX = 100.0   # wool premium only; $1-wool boards stay dormant
_V77_STRAW_MIN_PX = 120.0  # strawberry premium (uncontested sink; v70b lesson)
_V77_WOOL_MIN_QTY = 6      # shed thresholds (_X-proven)
_V77_SHED_PRESSURE = 55    # total shed threshold (_X-proven)
_V77_WOOL_RESERVE = 2      # keep for schedule program
_V77_WOOL_CAP = 8          # small bursts to limit price impact
_V77_WOOL_FROM = 240       # d10+: herd built, avoid early cash disruption


def _v77_wool_dump(action, shed, obs, exec_turn):
    """v77: dump surplus wool/strawberry under shed pressure into premium prices.

    Schedule sell program holds 8-23 WOOL into the $1 crash on sustained-wool
    boards (live -$8-25k) and holds 6-17 STRAW into $1 troughs (seed5 +$980
    locally). Small surplus bursts front-run the crash. MILK deliberately
    excluded: milk dumps ablated -$634 on seed1 (endogenous price trap).
    Identity unless in-window AND premium price AND pressure AND free slot.
    Mirror-safe: pure function of own shed + shared prices."""
    if not _V77_WOOLDUMP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V77_WOOL_FROM:
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        wool_px = float(prices.get("WOOL", 0) if isinstance(prices, dict) else 0)
        straw_px = float(prices.get("STRAWBERRY", 0) if isinstance(prices, dict) else 0)
    except (TypeError, ValueError, AttributeError):
        return action
    try:
        shed_d = shed or {}
        wool = max(0, int(_get(shed_d, "WOOL", 0) or 0))
        straw = max(0, int(_get(shed_d, "STRAWBERRY", 0) or 0))
        total = sum(max(0, int(v or 0)) for v in dict(shed_d or {}).values()
                    if isinstance(v, (int, float)))
    except (TypeError, ValueError, AttributeError):
        return action
    if total < _V77_SHED_PRESSURE:
        return action
    try:
        mkt = action.get("market") or []
    except AttributeError:
        return action
    if wool >= _V77_WOOL_MIN_QTY and wool_px >= _V77_WOOL_MIN_PX and len(mkt) < 10:
        qty = min(wool - _V77_WOOL_RESERVE, _V77_WOOL_CAP)
        if qty > 0:
            mkt = list(mkt) + [["SELL", "WOOL", int(qty)]]
    if straw >= _V77_WOOL_MIN_QTY and straw_px >= _V77_STRAW_MIN_PX and len(mkt) < 10:
        qty = min(straw - _V77_WOOL_RESERVE, _V77_WOOL_CAP)
        if qty > 0:
            mkt = list(mkt) + [["SELL", "STRAWBERRY", int(qty)]]
    action["market"] = mkt
    return action

'''

FUNC_ANCHOR = "def _wheat_guard(action, farm, shed, exec_turn):"

CALL_ANCHOR = """            action = _wheat_guard(action, farm, shed_now2, st["exec_turn"])
        if _V76_FEEDSKIP_ON:"""
CALL_REPLACEMENT = """            action = _wheat_guard(action, farm, shed_now2, st["exec_turn"])
        if _V77_WOOLDUMP_ON:
            action = _v77_wool_dump(action, shed_now2, obs, st["exec_turn"])
        if _V76_FEEDSKIP_ON:"""

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

# v67 lesson: zero new collisions with stan core / wrapper names.
for name in ("_v77_wool_dump", "_V77_WOOLDUMP_ON",
             "_V77_WOOL_MIN_PX", "_V77_STRAW_MIN_PX", "_V77_WOOL_MIN_QTY",
             "_V77_SHED_PRESSURE", "_V77_WOOL_RESERVE", "_V77_WOOL_CAP",
             "_V77_WOOL_FROM"):
    assert src.count(name) == 0, name
assert src.count(FUNC_ANCHOR) == 1
assert src.count(CALL_ANCHOR) == 1

out = src.replace(FUNC_ANCHOR, WOOLDUMP_CODE.strip("\n") + "\n\n\n" + FUNC_ANCHOR, 1)
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v77 surplus portfolio (wool+straw dump) on v76 stack"""'
       + out[end_ds + 3:])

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
print("blobs identical to v76: OK")

print("Verifying v77 entrypoints...")
spec = importlib.util.spec_from_file_location("v77_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V77_WOOLDUMP_ON is True and mod._V77_WOOL_FROM == 240
assert callable(mod._v77_wool_dump)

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

# Guard unit checks (pure function).
g = mod._v77_wool_dump
px_hi = {"market": {"prices": {"WOOL": 240, "STRAWBERRY": 0}}}
px_lo = {"market": {"prices": {"WOOL": 50, "STRAWBERRY": 0}}}
px_straw = {"market": {"prices": {"WOOL": 0, "STRAWBERRY": 200}}}
shed_hot = {"WOOL": 11, "WHEAT": 30, "FERTILIZER": 16, "MILK": 3}  # total 60
shed_low = {"WOOL": 11, "WHEAT": 10}  # total 21, no pressure
shed_thin = {"WOOL": 3, "WHEAT": 40, "FERTILIZER": 20}  # wool < 6
shed_straw = {"STRAWBERRY": 9, "WHEAT": 35, "FERTILIZER": 18}  # total 62
base = {"market": []}
r = g(dict(market=[]), shed_hot, px_hi, 600)
assert r == {"market": [["SELL", "WOOL", 8]]}, r  # min(11-2,8)=8
r = g(dict(market=[]), shed_hot, px_lo, 600)
assert r == {"market": []}, r  # price gate
r = g(dict(market=[]), shed_low, px_hi, 600)
assert r == {"market": []}, r  # no pressure
r = g(dict(market=[]), shed_thin, px_hi, 600)
assert r == {"market": []}, r  # thin wool
r = g(dict(market=[]), shed_hot, px_hi, 100)
assert r == {"market": []}, r  # off-window
r = g(dict(market=[]), shed_straw, px_straw, 600)
assert r == {"market": [["SELL", "STRAWBERRY", 7]]}, r  # min(9-2,8)=7
r = g(dict(market=[]), dict(shed_hot, STRAWBERRY=9), {"market": {"prices": {"WOOL": 240, "STRAWBERRY": 200}}}, 600)
assert r == {"market": [["SELL", "WOOL", 8], ["SELL", "STRAWBERRY", 7]]}, r  # both fire
full = {"market": [["SELL", "X", 1]] * 10}
assert g(dict(market=[["SELL", "X", 1]] * 10), shed_hot, px_hi, 600) == full
print("Smoke passed (incl. guard unit checks + 2-arg server entrypoint).")

print(f"Packaging {TAR}...")
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print(f"OK {TAR} ({os.path.getsize(TAR):,} bytes)")
