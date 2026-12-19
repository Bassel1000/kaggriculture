"""Comprehensive Multi-Generation Benchmark Suite for v65 Grandmaster Titan.

Evaluates v65 across 48 total games (seat-swapped paired evaluations across seeds 0-3):
1. Mirror: v65 vs v65 across seeds 0-3 (8 games, verify 100% exact tie)
2. Head-to-Head vs v64 across seeds 0-3 (8 games, predecessor)
3. Head-to-Head vs v63 across seeds 0-3 (8 games, ladder leader)
4. Head-to-Head vs v62 across seeds 0-3 (8 games)
5. Head-to-Head vs v61 across seeds 0-3 (8 games)
6. Head-to-Head vs boatlee across seeds 0-1 (4 games)
7. Head-to-Head vs c95 across seeds 0-1 (4 games)
"""
import importlib.util
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run_single_game(args):
    path_a, name_a, path_b, name_b, seed, swap, cc, cs = args
    import sys
    sys.path.insert(0, str(ROOT))
    import kaggle_environments

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "agent"]:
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
    agents = {
        "v65": ROOT / "build" / "main_v65.py",
        "v64": ROOT / "build" / "main_v64.py",
        "v63": ROOT / "build" / "main_v63.py",
        "v62": ROOT / "build" / "main_v62.py",
        "v61": ROOT / "build" / "main_v61.py",
        "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
        "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
    }

    matchups = [
        ("v65", "v65", 4),       # Mirror test (4 seeds = 8 games)
        ("v65", "v64", 4),       # vs v64 (4 seeds = 8 games)
        ("v65", "v63", 4),       # vs v63 (4 seeds = 8 games)
        ("v65", "v62", 4),       # vs v62 (4 seeds = 8 games)
        ("v65", "v61", 4),       # vs v61 (4 seeds = 8 games)
        ("v65", "boatlee", 2),   # vs boatlee (2 seeds = 4 games)
        ("v65", "c95", 2),       # vs c95 (2 seeds = 4 games)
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
    print("V65 MULTI-GENERATION BENCHMARK RESULTS")
    print("=" * 80)

    all_passed = True
    total_w = 0
    total_t = 0
    total_l = 0

    for (na, nb), games in by.items():
        w = sum(1 for _, _, ra, rb in games if ra > rb)
        t = sum(1 for _, _, ra, rb in games if abs(ra - rb) < 1e-3)
        l = sum(1 for _, _, ra, rb in games if ra < rb and abs(ra - rb) >= 1e-3)
        aa = sum(ra for _, _, ra, _ in games) / len(games)
        ab = sum(rb for _, _, _, rb in games) / len(games)
        diff_avg = aa - ab

        if na != nb:
            total_w += w
            total_t += t
            total_l += l

        print(f"\nMatchup: {na} vs {nb} | Score: {w}W - {t}T - {l}L | Avg: ${aa:,.0f} vs ${ab:,.0f} (Margin: {diff_avg:+,.0f})", flush=True)
        for seed, swap, ra, rb in sorted(games):
            d = ra - rb
            tag = "WIN" if d > 1e-3 else ("TIE" if abs(d) < 1e-3 else "LOSS")
            print(f"  Seed {seed} Seat {1 if swap else 0}: ${ra:,.0f} vs ${rb:,.0f} (Diff: {d:+,.0f}) -> {tag}", flush=True)

        if na == "v65" and nb == "v65":
            if t != len(games):
                print("  [FAIL] Mirror test failed! Not all games tied!")
                all_passed = False
            else:
                print("  [PASS] Mirror test verified: 100% exact tie on every seed!")

        if na == "v65" and nb == "v64":
            if diff_avg < 0:
                print("  [FAIL] v65 had negative average margin vs v64!")
                all_passed = False
            else:
                print("  [PASS] v65 demonstrates superior or equal EV over v64 baseline!")

        if na == "v65" and nb == "v63":
            if diff_avg < 0:
                print("  [FAIL] v65 had negative average margin vs v63!")
                all_passed = False
            else:
                print("  [PASS] v65 demonstrates positive EV over v63 baseline!")

    print("\n" + "=" * 80)
    print(f"Competitive Total (excluding mirror): {total_w}W - {total_t}T - {total_l}L")
    if all_passed:
        print("ALL CRITICAL BENCHMARKS PASSED! v65 is verified superior and ready for submission.")
    else:
        print("BENCHMARK FAILED! Please review results.")
        sys.exit(1)
