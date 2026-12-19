"""Benchmark Suite for v68b Grandmaster Titan (Triage + Sheep-Sub gate).

48 total games (seat-swapped paired evaluations):
1. Mirror: v68b vs v68b seeds 0-3 (8 games, verify exact tie: gate dormant)
2. Head-to-Head vs v68a seeds 0-7 (16 games, predecessor; gate dormant vs
   stan-clones -> expect ties except crash seed 5)
3. Head-to-Head vs sparring (early 9S) seeds 0,1,5 (6 games, gate live-fire)
4. Head-to-Head vs v66 seeds 0-3 (8 games)
5. Head-to-Head vs v63 seeds 0-3 (8 games)
6. Head-to-Head vs c95 seeds 0-1 (4 games)
Total: 50 games.
"""
import importlib.util
import os
import pathlib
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
        "v68b": ROOT / "build" / "main_v68b.py",
        "v68a": ROOT / "build" / "main_v68.py",
        "v66": ROOT / "build" / "main_v66.py",
        "v63": ROOT / "build" / "main_v63.py",
        "spar": ROOT / "rivals" / "sheep_spar.py",
        "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
    }

    matchups = [
        ("v68b", "v68b", [0, 1, 2, 3]),
        ("v68b", "v68a", [0, 1, 2, 3, 4, 5, 6, 7]),
        ("v68b", "spar", [0, 1, 5]),
        ("v68b", "v66", [0, 1, 2, 3]),
        ("v68b", "v63", [0, 1, 2, 3]),
        ("v68b", "c95", [0, 1]),
    ]

    tasks = []
    for na, nb, seeds in matchups:
        pa = agents[na]
        pb = agents[nb]
        for s in seeds:
            for swap in (False, True):
                tasks.append((pa, na, pb, nb, s, swap, 24, 4))

    print(f"=== Running v68b Benchmark Suite ({len(tasks)} Games) ===")
    print(f"Parallel Execution on {os.cpu_count()} CPU threads...\n")

    results = {}
    with ProcessPoolExecutor(max_workers=min(os.cpu_count() or 4, 8)) as executor:
        for res in executor.map(run_single_game, tasks):
            na, nb, seed, swap, ra, rb = res
            pair_key = (na, nb)
            if pair_key not in results:
                results[pair_key] = []
            results[pair_key].append((seed, swap, ra, rb))
            margin = ra - rb
            tag = "TIE " if margin == 0 else ("WIN " if margin > 0 else "LOSS")
            seat_str = "S1" if swap else "S0"
            print(f"[{tag}] {na} vs {nb:7s} | Seed {seed} {seat_str} | {na}: ${ra:,.0f} vs {nb}: ${rb:,.0f} | Margin: {margin:+,.0f}", flush=True)

    print("\n" + "=" * 60)
    print("FINAL SUMMARY BENCHMARK RESULTS FOR v68b")
    print("=" * 60)

    total_w, total_t, total_l = 0, 0, 0
    for (na, nb), games in results.items():
        w = sum(1 for _, _, ra, rb in games if ra > rb)
        t = sum(1 for _, _, ra, rb in games if ra == rb)
        l = sum(1 for _, _, ra, rb in games if ra < rb)
        avg_a = sum(ra for _, _, ra, _ in games) / len(games)
        avg_b = sum(rb for _, _, _, rb in games) / len(games)
        margin = avg_a - avg_b
        print(f"{na} vs {nb:7s} ({len(games):2d} games): {w}W - {t}T - {l}L | Avg: ${avg_a:,.0f} vs ${avg_b:,.0f} | Net: {margin:+,.0f}/game")
        if nb != na and nb != "spar":
            total_w += w
            total_t += t
            total_l += l

    comp_games = total_w + total_t + total_l
    print("-" * 60)
    print(f"Competitive Total (excl sparring): {total_w}W - {total_t}T - {total_l}L ({total_w/comp_games*100:.1f}% Win Rate, {(total_w+total_t)/comp_games*100:.1f}% Non-Loss Rate)")
    print("=" * 60)
