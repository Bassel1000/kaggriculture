import importlib.util, pathlib, json, copy, sys, os, shutil, tarfile, hashlib
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

# Ensure standalone main_v60.py and submission_v60.tar.gz paths
main_py = ROOT / "build" / "main.py"
main_v60_py = ROOT / "build" / "main_v60.py"
sub_v60_tar = ROOT / "build" / "submission_v60.tar.gz"


def run_single_game(args):
    path_a, name_a, path_b, name_b, seed, swap, cfg_center, cfg_shop = args
    import kaggle_environments

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
            if hasattr(mod, attr):
                return getattr(mod, attr)
        raise ValueError(f"No agent in {path}")

    ag_a = load(path_a, name_a)
    ag_b = load(path_b, name_b)

    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": cfg_center, "townShopSellInterval": cfg_shop}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)

    if swap:
        env.run([ag_b, ag_a])
        ra = env.steps[-1][1].reward or 0
        rb = env.steps[-1][0].reward or 0
    else:
        env.run([ag_a, ag_b])
        ra = env.steps[-1][0].reward or 0
        rb = env.steps[-1][1].reward or 0

    return name_a, name_b, seed, swap, ra, rb


if __name__ == "__main__":
    if main_py.exists():
        shutil.copyfile(main_py, main_v60_py)
        with tarfile.open(sub_v60_tar, "w:gz") as tar:
            tar.add(main_py, arcname="main.py")
        size = os.path.getsize(sub_v60_tar)
        sha = hashlib.sha256(open(sub_v60_tar, "rb").read()).hexdigest()[:16]
        print(f"Verified submission_v60.tar.gz ({size:,} bytes, sha256={sha})", flush=True)

    agents = {
        "v60": ROOT / "build" / "main.py",
        "v59": ROOT / "build" / "main_v59.py",
        "v58": ROOT / "build" / "main_v58.py",
        "v57": ROOT / "build" / "main_v57.py",
        "v56": ROOT / "build" / "main_v56.py",
        "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
        "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
    }
    for ag_name, ag_p in agents.items():
        if not ag_p.exists():
            raise FileNotFoundError(f"Agent file for {ag_name} not found at {ag_p}.")

    matchups = [
        ("v60", "boatlee"),
        ("v60", "c95"),
        ("v60", "v59"),
        ("v60", "v58"),
        ("v60", "v57"),
        ("v60", "v56"),
        ("v60", "v60"),
    ]

    tasks = []
    for name_a, name_b in matchups:
        for seed in range(4):
            for swap in (False, True):
                tasks.append((agents[name_a], name_a, agents[name_b], name_b, seed, swap, 24, 4))

    print(f"Running {len(tasks)} benchmark games in parallel...", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_single_game, tasks))

    by_matchup = {}
    for name_a, name_b, seed, swap, ra, rb in results:
        key = (name_a, name_b)
        if key not in by_matchup:
            by_matchup[key] = {"scores_a": [], "scores_b": [], "wins": [0, 0], "ties": 0}
        by_matchup[key]["scores_a"].append(ra)
        by_matchup[key]["scores_b"].append(rb)
        if ra > rb:
            by_matchup[key]["wins"][0] += 1
        elif rb > ra:
            by_matchup[key]["wins"][1] += 1
        else:
            by_matchup[key]["ties"] += 1

    print("\n" + "=" * 80, flush=True)
    print("v60 BENCHMARK RESULTS (8 seat-swapped games across 4 seeds per matchup):", flush=True)
    print("=" * 80, flush=True)
    for (name_a, name_b), d in by_matchup.items():
        avg_a = sum(d["scores_a"]) / len(d["scores_a"])
        avg_b = sum(d["scores_b"]) / len(d["scores_b"])
        diff = avg_a - avg_b
        w, l, t = d["wins"][0], d["wins"][1], d["ties"]
        print(f"{name_a:10s} vs {name_b:10s}: {w}W - {t}T - {l}L | Avg: {avg_a:>7,.0f} vs {avg_b:>7,.0f} (Margin: {diff:>+7,.0f})", flush=True)
