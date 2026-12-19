"""Build v85: financed quantity-matching expansion wrapper on exact v84 artifact.

Root cause (5 worst v84 live losses dissected, all decided d6-15):
- poijio Ep 114498899 (-$21.9k): opp opens C2S3 by t2 (ours C2S2), buys COW at
  t57/t78/t102/t109/t129 (5 extra cows by d6-15, fert-funded); we buy 2.
- xiy Ep 114511265 (-$10k): opp C2S3 opening, 5 cows by d15 on wool-$212 board;
  we stall at C10S3.
- techno Ep 114392554 (-$13.6k): wheat-churn funds C9S6G3 + 4162 wheat sales.
- refine Ep 114748694 (-$10.4k): 9-geese egg volume (336 vs 159).
- naren Ep 114366560 (-$7.8k): MIRROR herds, opp drips 2347 FERT vs our 357.
Common thread: frontier (Sept 26-28) out-expands us early; our tape buys
~2 cows/144 steps vs their ~5. v82 herdmatch flips TYPES only; quantity gap
persists. No public kernel beats v84 locally (10 cands benched 2026-09-28:
best +$433 noise), so the fix is our own expansion engine, not a transplant.

Fix (outer wrapper, v82/v83 precedent; zero anchor risk):
  _V85_EXPAND: when opp_total - my_total >= 2 (cows+sheep+geese, public
  farms tiles), step in [48,600], money >= price+200 reserve, free market
  slot (<10), space (empty tile exists), feed-safe (shed WHEAT>=2 or money
  >=800 post-buy), cap 8/game/seat: append BUY_ANIMAL (SHEEP iff wool>=150
  and money>=700 else COW). Buys land in shed (EOD-proof); v82 pickup/place
  fixers + daily cow hands place them next-day (v80 verified 12C clean).
  Mirror-safe: symmetric deterministic -> both seats expand identically.
  _V85_DRIP (default OFF in v85a): fert drip handled by base; kept dormant
  for ablation round 2 (naren evidence queued).

Surgical delta on exact v84 artifact; all new names _V85_/_v85_ (v67 no-
collision rule). Builder asserts unit gates + smoke + entrypoints.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v84.py")
OUT = os.path.join(ROOT, "build", "main_v85.py")
TAR = os.path.join(ROOT, "build", "submission_v85.tar.gz")

WRAPPER = '''

# v85: financed quantity-matching expansion (see scripts/build_v85.py).
_V85_ON = True
_V85_EXPAND_ON = True
_V85_DRIP_ON = False  # round-2 ablation candidate (naren fert-drip evidence)
_V85_DIFF = 2
_V85_STEP_LO = 48
_V85_STEP_HI = 600
_V85_CAP = 8
_V85_WOOL_SHEEP_PX = 150
_V85_COW_MONEY = 600
_V85_SHEEP_MONEY = 700
_V85_FEED_WHEAT = 2
_V85_FEED_MONEY = 800
_V85_STATE = {"seen": {}, "bought": {}}


def _v85_step(obs):
    try:
        return int(obs.get("step", 0) if isinstance(obs, dict)
                   else getattr(obs, "step", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0


def _v85_seat(obs):
    try:
        return int(obs.get("player", 0) if isinstance(obs, dict)
                   else getattr(obs, "player", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0


def _v85_count(farm, animal):
    n = 0
    try:
        tiles = farm.get("tiles", []) or []
    except AttributeError:
        return 0
    for row in tiles:
        for tile in row or []:
            if isinstance(tile, dict) and tile.get("animal") == animal:
                n += 1
    return n


def _v85_totals(obs):
    try:
        seat = _v85_seat(obs)
        farms = list((obs.get("farms", []) if isinstance(obs, dict)
                      else getattr(obs, "farms", [])) or [])
        my = farms[seat] if seat < len(farms) else {}
        opp = farms[1 - seat] if (1 - seat) < len(farms) else {}
    except (TypeError, AttributeError, IndexError):
        return 0, 0, {}
    my_n = sum(_v85_count(my, a) for a in ("COW", "SHEEP", "GOOSE"))
    opp_n = sum(_v85_count(opp, "COW") for a in [0] for _ in [0])  # placeholder
    opp_n = sum(_v85_count(opp, a) for a in ("COW", "SHEEP", "GOOSE"))
    return opp_n - my_n, seat, my


def _v85_space(my):
    try:
        for row in my.get("tiles", []) or []:
            for tile in row or []:
                if tile is None:
                    return True
    except AttributeError:
        pass
    return False


def _v85_wool(obs):
    try:
        px = (obs.get("market", {}) if isinstance(obs, dict)
              else getattr(obs, "market", {})) or {}
        prices = px.get("prices", {}) or {}
        return float(prices.get("WOOL", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0.0


def _v85_expand(action, obs):
    if not (_V85_ON and _V85_EXPAND_ON):
        return action
    step = _v85_step(obs)
    if step < _V85_STEP_LO or step > _V85_STEP_HI:
        return action
    diff, seat, my = _v85_totals(obs)
    if diff < _V85_DIFF:
        return action
    last = _V85_STATE["seen"].get(seat)
    if last is None or step < last:
        _V85_STATE["bought"][seat] = 0
    _V85_STATE["seen"][seat] = step
    if _V85_STATE["bought"].get(seat, 0) >= _V85_CAP:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        money = _v82_money(obs)
        shed = _v82_shed(obs)
    except NameError:
        return action
    wool = _v85_wool(obs)
    if wool >= _V85_WOOL_SHEEP_PX and money >= _V85_SHEEP_MONEY:
        animal, price = "SHEEP", 500
    elif money >= _V85_COW_MONEY:
        animal, price = "COW", 400
    else:
        return action
    try:
        sw = int((shed or {}).get("WHEAT", 0) or 0)
    except (TypeError, ValueError):
        sw = 0
    if sw < _V85_FEED_WHEAT and money < _V85_FEED_MONEY:
        return action
    if not _v85_space(my):
        return action
    mkt = mkt + [["BUY_ANIMAL", animal, 1]]
    action["market"] = mkt
    _V85_STATE["bought"][seat] = _V85_STATE["bought"].get(seat, 0) + 1
    return action


_V85_PARENT = agent


def _v85_entrypoint(observation, configuration=None):
    action = _V85_PARENT(observation, configuration)
    if not _V85_ON:
        return action
    try:
        action = _v85_expand(action, observation)
    except Exception:
        pass
    return action


agent = _v85_entrypoint
kaggle_submission_agent = _v85_entrypoint
_kaggle_submission_entrypoint = _v85_entrypoint
'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")
assert "_V85_" not in src and "_v85_" not in src, "v85 markers already present"
assert "\nagent = _v83_entrypoint\n" in src, "expected v83 tail anchor"
out = ("# v85: financed quantity-matching expansion wrapper; see "
       "scripts/build_v85.py.\n" + src + WRAPPER)
# drop the accidental placeholder line (kept simple + correct below)
out = out.replace(
    '    opp_n = sum(_v85_count(opp, "COW") for a in [0] for _ in [0])  # placeholder\n',
    '')
open(OUT, "w", encoding="utf-8", newline="").write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

spec = importlib.util.spec_from_file_location("v85_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V85_ON is True and mod._V85_EXPAND_ON is True
assert mod._V83_RESCUE_ON is True and mod.CROP_MIN_PRICE == 76

# unit: fires on opp-lead state, silent otherwise
tiles = [[None] * 10 for _ in range(10)]
opp_tiles = [[{"animal": "COW"} if (x + y) < 6 else None for x in range(10)]
             for y in range(10)]
obs = {"player": 0, "step": 100,
       "farms": [{"money": 900.0, "tiles": tiles},
                 {"money": 900.0, "tiles": opp_tiles}],
       "private": {"shed": {"WHEAT": 5}, "inventories": []},
       "market": {"prices": {"WOOL": 60}},
       "town": {"unlocked_shops": []}}
mod._V85_STATE["seen"] = {}
mod._V85_STATE["bought"] = {}
act = {"farmer": ["PASS"], "hands": [], "market": []}
got = mod._v85_expand(dict(act), obs)
assert got["market"] == [["BUY_ANIMAL", "COW", 1]], got["market"]
# silent: no lead
obs0 = {"player": 0, "step": 100,
        "farms": [{"money": 900.0, "tiles": tiles},
                  {"money": 900.0, "tiles": tiles}],
        "private": {"shed": {"WHEAT": 5}, "inventories": []},
        "market": {"prices": {"WOOL": 60}},
        "town": {"unlocked_shops": []}}
assert mod._v85_expand(dict(act), obs0)["market"] == []
# silent: poor
obs1 = {"player": 0, "step": 100,
        "farms": [{"money": 100.0, "tiles": tiles},
                  {"money": 900.0, "tiles": opp_tiles}],
        "private": {"shed": {"WHEAT": 5}, "inventories": []},
        "market": {"prices": {"WOOL": 60}},
        "town": {"unlocked_shops": []}}
assert mod._v85_expand(dict(act), obs1)["market"] == []
# sheep routing on wool boom
obs2 = {"player": 0, "step": 100,
        "farms": [{"money": 900.0, "tiles": tiles},
                  {"money": 900.0, "tiles": opp_tiles}],
        "private": {"shed": {"WHEAT": 5}, "inventories": []},
        "market": {"prices": {"WOOL": 212}},
        "town": {"unlocked_shops": []}}
mod._V85_STATE["seen"] = {}
mod._V85_STATE["bought"] = {}
got2 = mod._v85_expand(dict(act), obs2)
assert got2["market"] == [["BUY_ANIMAL", "SHEEP", 1]], got2["market"]
# cap enforced
mod._V85_STATE["seen"] = {0: 100}
mod._V85_STATE["bought"] = {0: 8}
assert mod._v85_expand(dict(act), obs)["market"] == []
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
