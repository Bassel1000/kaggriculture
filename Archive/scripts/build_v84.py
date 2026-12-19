"""Build v84: fix dead V219 late-tomato gate on v83.

Root cause (5 worst v83 live losses dissected, all decided t480-720):
- Ep 114181298 (-$8,443 vs cccyou): mirror-identical to t431 (same herd,
  crops, cash). Opp plants 10 TOMATO d18-21, harvests 80 units at $190-204
  = ~$14k = the entire swing. Our V219 finite-tomato leg (EXP-155/prvsiyan
  V221B, lines ~1236-1481) NEVER fired.
- Bug: `_v219_qualifies` requires
    sum(s in ('PIZZA_SHOP','FARMERS_MARKET') for s in shops) >= 3
  but PIZZA_SHOP + FARMERS_MARKET unlock at most once each per season
  (max sum = 2). Gate is UNREACHABLE; the whole public family (v83, h2965,
  tetsu, multi) carries the same dead gate. Opp runs a fixed copy.
- At step 432 of that loss every other condition HELD: 10x10, quads
  {NW,NE,SW}, money $36k>=$12k, tomato $82>=$70, both tomato shops present,
  no tomato seeds/shed/crops, SE locked, no late BUY_LAND / native tomato
  in ANY of the 41 route tapes (verified by tape_gate.py).

Fix (one line, surgical delta on exact v83 artifact, v67 precedent):
  `< 3` -> `< 2` (require BOTH tomato-demand shops).
Design notes:
- Mirror-safe: gate reads public shops/prices + symmetric private state;
  in self-play both seats decide identically (bench must show v84-vs-v83
  $0 ties wherever the gate stays dormant, and symmetric firing_sn).
- Bounded risk: commit ~= $4k SE land + $500 seeds + hires from $12k+ bank
  with $3k+$4.5k reserves; worst case (tomato crashes d26-29) loses ~$5k
  vs +$8-14k upside on firing boards (cccyou: +$14.4k revenue).
- Fires only on strong-tomato boards (~pizza+farmers both out + $70+ at
  d18); dormant elsewhere by construction.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v83.py")
OUT = os.path.join(ROOT, "build", "main_v84.py")
TAR = os.path.join(ROOT, "build", "submission_v84.tar.gz")

OLD = ("    if sum(s in ('PIZZA_SHOP','FARMERS_MARKET') "
       "for s in obs['town']['unlocked_shops']) < 3:")
NEW = ("    if sum(s in ('PIZZA_SHOP','FARMERS_MARKET') "
       "for s in obs['town']['unlocked_shops']) < 2:  # v84: was < 3 "
       "(unreachable; PIZZA+FARMERS unlock <=1 each/season)")
OLD2 = "CROP_MIN_PRICE=70"
NEW2 = ("CROP_MIN_PRICE=76  # v84: was 70; d18=73 boards lose -$1.8k "
        "(seeds 10/18/21/23: late $82-86 never repays ~$5k); d18=79 wins "
        "+$4.8k (seeds 19/20, v83 old-gate), d18=82 wins +$14k live "
        "(cccyou Ep 114181298: late $204)")

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")
assert src.count(OLD) == 1, "gate line not found exactly once: %d" % src.count(OLD)
assert src.count(OLD2) == 1, "price const not found exactly once"
assert "_V84_" not in src
out = src.replace(OLD, NEW).replace(OLD2, NEW2)
assert out.count(NEW) == 1 and out.count(NEW2) == 1
# marker provenance header (kept minimal, one comment line at top)
out = ("# v84: V219 late-tomato gates fixed (shops < 3 -> < 2, price 70 -> 76); "
       "see scripts/build_v84.py.\n" + out)

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

print("Verifying v84 entrypoints...")
spec = importlib.util.spec_from_file_location("v84_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V83_RESCUE_ON is True and mod._V83_FLOOR_ON is False
assert mod.CROP_MIN_PRICE == 76

# unit: gate qualifies on the cccyou step-432 state (all conds met).
farm_tiles = [["LOCKED"] * 10 for _ in range(10)]
for y in range(10):
    for x in range(10):
        q = ("NW" if x < 5 and y < 5 else "NE" if x >= 5 and y < 5
             else "SW" if x < 5 and y >= 5 else "SE")
        if q != "SE":
            farm_tiles[y][x] = None
obs = {"player": 0, "step": 432, "day": 18, "hour": 0,
       "farms": [{"money": 36424.0, "tiles": farm_tiles,
                  "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW", "NE", "SW"],
                  "hires_today": 0}],
       "private": {"shed": {}, "seeds": {},
                   "inventories": [{}]},
       "market": {"prices": {"TOMATO": 82}},
       "town": {"unlocked_shops": ["FARMERS_MARKET", "PIZZA_SHOP", "BAKERY",
                                   "SMOOTHIE_SHOP", "SMOOTHIE_SHOP", "SMOOTHIE_SHOP"]}}
native = {"route": sorted(mod._IMPL.chassis.routes.keys())[0]}
assert mod._v219_qualifies(obs, native) is True, "gate must qualify"
# negative: only one tomato shop -> no fire.
obs2 = dict(obs)
obs2["town"] = {"unlocked_shops": ["PIZZA_SHOP", "BAKERY"]}
assert mod._v219_qualifies(obs2, native) is False, "single shop must not qualify"
# negative: d18 tomato 73 (seed-10 losers) -> no fire.
obs3 = dict(obs)
obs3["market"] = {"prices": {"TOMATO": 73}}
assert mod._v219_qualifies(obs3, native) is False, "73 must not qualify"
# positive: d18 tomato 79 (seed-19 winners) -> fires.
obs4 = dict(obs)
obs4["market"] = {"prices": {"TOMATO": 79}}
assert mod._v219_qualifies(obs4, native) is True, "79 must qualify"
print("Gate unit checks passed (fires on cccyou-432 state, silent on 1-shop).")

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
