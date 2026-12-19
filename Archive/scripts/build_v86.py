"""Build v86: tomato-gate loosen + terminal fert dump on exact v85 artifact.

Root causes (v84 live loss Ep 114366560 dissected to executed-cash truth):
- Terminal cash t648-719: naren +$33.5k vs us +$20.9k (real $12.6k gap).
  Requested-revenue overstates (partial fills), but direction holds.
- TOMATO: naren plants 10 (fixed copy) at d18=$75/pizza-only, sells ~68 @
  ~$197 terminally (~+$10k real). Our v84 gate (both shops + $76+) stays
  shut: price $75<76 AND no FARMERS_MARKET. Calibration overfit to 4 local
  seeds; live $75/pizza-only boards pay ~$200 late (shop-count demand).
- FERT: both collect alike; naren requests 2044 terminal (fills bounded by
  ~70 avail) vs our 58. SELL-side suppression strands collect->sell loop.

Fix (delta on exact v85 artifact):
1. CROP_MIN_PRICE 76 -> 72 (covers 73-75 live payers; local 73-losers
   re-measured in bench).
2. Shop gate `< 2` -> `< 1` (PIZZA or FARMERS suffices; naren won with
   pizza-only x4).
3. _V86_TERMDUMP (outer wrapper, additive-only): steps 648-719, free slot
   (<10), shed FERT avail (net of native SELL FERT) > 0, px > 1: append
   SELL FERTILIZER min(avail, 24). Fills-bounded (engine partial-fills),
   native keeps slot priority. Mirror-safe (symmetric).
_V85_EXPAND untouched. All new names _V86_/_v86_.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v85.py")
OUT = os.path.join(ROOT, "build", "main_v86.py")
TAR = os.path.join(ROOT, "build", "submission_v86.tar.gz")

OLD2 = "CROP_MIN_PRICE=76"
assert OLD2 in open(SRC, encoding="utf-8").read(), "price const anchor lost"

WRAPPER = '''

# v86: terminal fert dump (see scripts/build_v86.py).
_V86_ON = True
_V86_DUMP_ON = True
_V86_STEP_LO = 648
_V86_STEP_HI = 719
_V86_MAXQ = 24


def _v86_step(obs):
    try:
        return int(obs.get("step", 0) if isinstance(obs, dict)
                   else getattr(obs, "step", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0


def _v86_px(obs):
    try:
        px = (obs.get("market", {}) if isinstance(obs, dict)
              else getattr(obs, "market", {})) or {}
        prices = px.get("prices", {}) or {}
        return float(prices.get("FERTILIZER", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0.0


def _v86_dump(action, obs):
    if not (_V86_ON and _V86_DUMP_ON):
        return action
    step = _v86_step(obs)
    if step < _V86_STEP_LO or step > _V86_STEP_HI:
        return action
    if _v86_px(obs) <= 1:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        shed = _v82_shed(obs)
    except NameError:
        return action
    try:
        have = int((shed or {}).get("FERTILIZER", 0) or 0)
    except (TypeError, ValueError):
        return action
    native = 0
    for o in mkt:
        try:
            if len(o or []) >= 3 and o[0] == "SELL" and o[1] == "FERTILIZER":
                native += int(o[2])
        except (TypeError, ValueError):
            continue
    avail = have - native
    if avail <= 0:
        return action
    action["market"] = mkt + [["SELL", "FERTILIZER", min(avail, _V86_MAXQ)]]
    return action


_V86_PARENT = agent


def _v86_entrypoint(observation, configuration=None):
    action = _V86_PARENT(observation, configuration)
    if not _V86_ON:
        return action
    try:
        action = _v85_expand(action, observation)
        action = _v86_dump(action, observation)
    except Exception:
        pass
    return action


agent = _v86_entrypoint
kaggle_submission_agent = _v86_entrypoint
_kaggle_submission_entrypoint = _v86_entrypoint
'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")
assert "_V86_" not in src and "_v86_" not in src, "v86 markers present"
# 1-2. loosen tomato gates (v84 values -> v86 values)
OLD_GATE = ("    if sum(s in ('PIZZA_SHOP','FARMERS_MARKET') "
            "for s in obs['town']['unlocked_shops']) < 2:")
assert src.count(OLD_GATE) == 1, "shop gate anchor: %d" % src.count(OLD_GATE)
NEW_GATE = ("    if sum(s in ('PIZZA_SHOP','FARMERS_MARKET') "
            "for s in obs['town']['unlocked_shops']) < 1:  # v86: was < 2 "
            "(naren Ep 114366560 wins +$10k tomato with pizza-only x4)")
NEW2 = ("CROP_MIN_PRICE=72  # v86: was 76; d18=75 live pays ~$200 late "
        "(naren Ep 114366560); local 73-boards re-measured in bench")
assert src.count(OLD2) == 1
out = src.replace(OLD_GATE, NEW_GATE).replace(OLD2, NEW2)
out = ("# v86: tomato gate loosened (shops<2-><1, price 76->72) + terminal "
       "fert dump; see scripts/build_v86.py.\n" + out + WRAPPER)
open(OUT, "w", encoding="utf-8", newline="").write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

spec = importlib.util.spec_from_file_location("v86_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V86_ON is True and mod._V85_EXPAND_ON is True
assert mod.CROP_MIN_PRICE == 72
assert mod._V83_RESCUE_ON is True

# unit: naren t432 state (tomato 75, pizza-only) must now qualify
farm_tiles = [["LOCKED"] * 10 for _ in range(10)]
for y in range(10):
    for x in range(10):
        q = ("NW" if x < 5 and y < 5 else "NE" if x >= 5 and y < 5
             else "SW" if x < 5 and y >= 5 else "SE")
        if q != "SE":
            farm_tiles[y][x] = None
obs = {"player": 0, "step": 432, "day": 18, "hour": 0,
       "farms": [{"money": 33205.0, "tiles": farm_tiles,
                  "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW", "NE", "SW"],
                  "hires_today": 0}],
       "private": {"shed": {}, "seeds": {},
                   "inventories": [{}]},
       "market": {"prices": {"TOMATO": 75}},
       "town": {"unlocked_shops": ["PET_CAFE", "BRUNCH_SPOT", "PIZZA_SHOP",
                                   "PIZZA_SHOP", "PIZZA_SHOP", "PIZZA_SHOP"]}}
native = {"route": sorted(mod._IMPL.chassis.routes.keys())[0]}
assert mod._v219_qualifies(obs, native) is True, "naren-75/pizza must fire"
obs73 = dict(obs)
obs73["market"] = {"prices": {"TOMATO": 73}}
assert mod._v219_qualifies(obs73, native) is True, "73 fires (bench measures)"
obs71 = dict(obs)
obs71["market"] = {"prices": {"TOMATO": 71}}
assert mod._v219_qualifies(obs71, native) is False, "71 still silent"
obs0 = dict(obs)
obs0["town"] = {"unlocked_shops": ["PET_CAFE", "BRUNCH_SPOT"]}
assert mod._v219_qualifies(obs0, native) is False, "no tomato shop silent"

# unit: dump appends on surplus, silent when none/floor/full
dobs = {"player": 0, "step": 700,
        "farms": [{"money": 50000.0, "tiles": farm_tiles}],
        "private": {"shed": {"FERTILIZER": 30}, "inventories": []},
        "market": {"prices": {"FERTILIZER": 16}},
        "town": {"unlocked_shops": []}}
assert mod._v86_dump({"market": []}, dobs)["market"] == [
    ["SELL", "FERTILIZER", 24]]
assert mod._v86_dump(
    {"market": [["SELL", "FERTILIZER", 10]]}, dobs)["market"] == [
    ["SELL", "FERTILIZER", 10], ["SELL", "FERTILIZER", 20]]
dobs1 = dict(dobs)
dobs1["market"] = {"prices": {"FERTILIZER": 1}}
assert mod._v86_dump({"market": []}, dobs1)["market"] == []
print("Gate unit checks passed.")

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10
print("Smoke passed (10-step self-play + all entrypoints).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))
