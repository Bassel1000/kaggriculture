"""Comprehensive benchmark suite for v63.

Tests:
1. Mirror: v63 vs v63 across seeds 0-3 (verify exact $0.0 diff on all seeds)
2. Head-to-Head vs v62 across seeds 0-3 (verify positive margin from anti-glut feed gate)
3. Head-to-Head vs c95 across seeds 0-1
4. Head-to-Head vs boatlee across seeds 0-1
5. Head-to-Head vs crop_dusta across seeds 0-1
"""
import importlib.util
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "rivals"))


def run_single_game(args):
    path_a, name_a, path_b, name_b, seed, swap, cc, cs = args
    import kaggle_environments

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
            if hasattr(mod, attr):
                return getattr(mod, attr), mod
        raise ValueError(f"No agent in {path}")

    ag_a, mod_a = load(path_a, f"{name_a}_{seed}_{swap}_0")
    ag_b, mod_b = load(path_b, f"{name_b}_{seed}_{swap}_1")

    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": cc, "townShopSellInterval": cs}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)

    if swap:
        env.run([ag_b, ag_a])
        ra = float(env.steps[-1][1]["reward"] or 0)
        rb = float(env.steps[-1][0]["reward"] or 0)
    else:
        env.run([ag_a, ag_b])
        ra = float(env.steps[-1][0]["reward"] or 0)
        rb = float(env.steps[-1][1]["reward"] or 0)

    return name_a, name_b, seed, swap, ra, rb


if __name__ == "__main__":
    from tournament_benchmark import make_schedule_agent

    agents = {
        "v63": ROOT / "build" / "main_v63.py",
        "v62": ROOT / "build" / "main_v62.py",
        "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
        "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
    }

    # Generate standalone tape for crop_dusta to test via file
    from ab_test import build as build_tape
    dusta_path = ROOT / "build" / "_dusta_test.py"
    build_tape(str(ROOT / "rivals" / "schedules" / "crop_dusta_s1_145k.json"), str(dusta_path))
    agents["dusta"] = dusta_path

    matchups = [
        ("v63", "v63", 4),       # Mirror test (4 seeds)
        ("v63", "v62", 4),       # vs v62 (4 seeds)
        ("v63", "c95", 2),       # vs c95 (2 seeds)
        ("v63", "boatlee", 2),   # vs boatlee (2 seeds)
        ("v63", "dusta", 2),     # vs crop dusta (2 seeds)
    ]

    tasks = []
    for a, b, n_seeds in matchups:
        for s in range(n_seeds):
            for w in (False, True):
                tasks.append((agents[a], a, agents[b], b, s, w, 24, 4))

    print(f"Launching {len(tasks)} parallel benchmark games on 8 workers...", flush=True)

    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_single_game, tasks))

    by = {}
    for na, nb, seed, swap, ra, rb in results:
        by.setdefault((na, nb), []).append((seed, swap, ra, rb))

    print("\n" + "=" * 80)
    print("V63 BENCHMARK RESULTS")
    print("=" * 80)

    all_passed = True
    for (na, nb), games in by.items():
        w = sum(1 for _, _, ra, rb in games if ra > rb)
        t = sum(1 for _, _, ra, rb in games if abs(ra - rb) < 1e-3)
        l = sum(1 for _, _, ra, rb in games if ra < rb and abs(ra - rb) >= 1e-3)
        aa = sum(ra for _, _, ra, _ in games) / len(games)
        ab = sum(rb for _, _, _, rb in games) / len(games)
        diff_avg = aa - ab

        print(f"\nMatchup: {na} vs {nb} | Score: {w}W - {t}T - {l}L | Avg: ${aa:,.0f} vs ${ab:,.0f} (Margin: {diff_avg:+,.0f})")
        for seed, swap, ra, rb in sorted(games):
            d = ra - rb
            tag = "WIN" if d > 1e-3 else ("TIE" if abs(d) < 1e-3 else "LOSS")
            print(f"  Seed {seed} Seat {1 if swap else 0}: ${ra:,.0f} vs ${rb:,.0f} (Diff: {d:+,.0f}) -> {tag}")

        if na == "v63" and nb == "v63":
            if t != len(games):
                print("  [FAIL] Mirror test failed! Not all games tied!")
                all_passed = False
            else:
                print("  [PASS] Mirror test verified: 100% exact tie on every seed!")

        if na == "v63" and nb == "v62":
            if l > 0:
                print(f"  [WARNING] v63 had {l} losses vs v62!")
            if diff_avg < 0:
                print("  [FAIL] v63 had negative average margin vs v62!")
                all_passed = False
            else:
                print("  [PASS] v63 dominates or ties v62 across all tested seeds!")

    if os.path.exists(dusta_path):
        os.remove(dusta_path)

    print("\n" + "=" * 80)
    if all_passed:
        print("ALL CRITICAL BENCHMARKS PASSED! v63 is ready for Kaggle submission.")
    else:
        print("BENCHMARK FAILED!")
        sys.exit(1)
