"""Isolate the two v87 changes on an identical board.

The forced-ramp run showed the pasture ramp is DESTRUCTIVE: it retasks idle
hands onto bare land and freezes cropland (our income engine is crops), costing
~$55k and creating stranded animals. This script A/Bs three variants of OUR
agent on the SAME seed/seat board so the only difference is the code under test:

  v86      baseline (space gate on bare dirt, no ramp)
  v87_fix  space-fix ONLY   (_V87_PASTURE_ON = False)
  v87_all  space-fix + ramp (_V87_PASTURE_ON = True, diff>=2 gate)

Metrics that matter: stranded animals in the shed at game end (UNSELLABLE,
kaggriculture.py:596 -> pure dead money), herd actually placed, and cash.

Usage:
  python scripts/verify_v87_isolate.py --seeds 3
"""
import argparse
import importlib.util
import json
import pathlib

import kaggle_environments

import sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from verify_v87_fire import ANIMALS, ANIMAL_COST, count_animals, count_pastures  # noqa: E402

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")


def load(which):
    spec = importlib.util.spec_from_file_location(which, str(ROOT / "build" / ("main_%s.py" % which)))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_variant(variant, seeds, rival):
    if variant == "v86":
        mod = load("v86")
    else:
        mod = load("v87")
        mod._V87_PASTURE_ON = (variant == "v87_all")
    agent = mod.agent
    rows = []
    for seed in range(seeds):
        for swap in (False, True):
            cfg = {"episodeSteps": 720, "seed": seed,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4}
            env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
            if swap:
                env.run([rival, agent]); si = 1
            else:
                env.run([agent, rival]); si = 0
            obs = env.steps[-1][si].observation
            seat = int(obs.get("player", 0) or 0)
            my = (obs.get("farms") or [])[seat]
            shed = {k: int(v or 0) for k, v in ((obs.get("private") or {}).get("shed") or {}).items()}
            stranded = {a: shed.get(a, 0) for a in ANIMALS if shed.get(a, 0)}
            rows.append({"variant": variant, "seed": seed, "swap": swap,
                         "money": float(my.get("money", 0) or 0),
                         "herd": sum(count_animals(my, a) for a in ANIMALS),
                         "pasture": count_pastures(my),
                         "stranded_usd": sum(shed.get(a, 0) * ANIMAL_COST[a] for a in ANIMALS)})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--rival", default="expander", choices=["expander", "v86"],
                    help="expander = v86 engine + animal/pasture racing (opens "
                         "the diff>=2 gate); v86 = clone rival (stays dormant)")
    ap.add_argument("--out", default="v87_isolate.json")
    a = ap.parse_args()
    if a.rival == "expander":
        from verify_v87_fire import make_expander
        _rival = make_expander(load("v86").agent, target=26)
    else:
        _rival = load("v86").agent
    all_rows = []
    print("=== v87 isolation vs {}: {} seeds x 2 seats x 3 variants ===".format(
        a.rival, a.seeds), flush=True)
    for variant in ("v86", "v87_fix", "v87_all"):
        rows = run_variant(variant, a.seeds, _rival)
        all_rows.extend(rows)
        n = len(rows)
        avg = lambda k: sum(r[k] for r in rows) / n  # noqa: E731
        stranded_games = sum(1 for r in rows if r["stranded_usd"] > 0)
        print("{:8}  money ${:>9,.0f}  herd {:>5.1f}  pasture {:>5.1f}  "
              "stranded ${:>7,.0f} ({} of {} games)".format(
                  variant, avg("money"), avg("herd"), avg("pasture"),
                  sum(r["stranded_usd"] for r in rows), stranded_games, n), flush=True)
    json.dump(all_rows, open(ROOT / a.out, "w"), indent=1)
    print("\nwrote", a.out)


if __name__ == "__main__":
    main()
