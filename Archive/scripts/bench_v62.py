"""v62 proof: wrappers-compat vs stan-raw + route check + full panel."""
import importlib.util, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")
sys.path.insert(0, str(ROOT / "rivals"))
from ab_test import build as build_tape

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
    (ag_a, mod_a) = load(path_a, name_a)
    (ag_b, mod_b) = load(path_b, name_b)
    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": cc, "townShopSellInterval": cs}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    if swap:
        env.run([ag_b, ag_a])
        ra = env.steps[-1][1]["reward"] or 0
        rb = env.steps[-1][0]["reward"] or 0
    else:
        env.run([ag_a, ag_b])
        ra = env.steps[-1][0]["reward"] or 0
        rb = env.steps[-1][1]["reward"] or 0
    route = None
    try:
        rs = getattr(mod_a, "_ROUTE", None)
        if isinstance(rs, dict):
            route = rs.get(1 if swap else 0)
    except Exception:
        pass
    return name_a, name_b, seed, swap, ra, rb, route

if __name__ == "__main__":
    build_tape(str(ROOT / "rivals" / "schedules" / "stanislav_cow.json"), str(ROOT / "build" / "_stan_raw.py"))
    agents = {
        "v62": ROOT / "build" / "main_v62.py",
        "stanraw": ROOT / "build" / "_stan_raw.py",
        "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
        "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
        "v59": ROOT / "build" / "main_v59.py",
        "v58": ROOT / "build" / "main_v58.py",
        "v57": ROOT / "build" / "main_v57.py",
        "v56": ROOT / "build" / "main_v56.py",
        "v61": ROOT / "build" / "main_v61.py",
    }
    matchups = [("v62", "stanraw"), ("v62", "boatlee"), ("v62", "c95"),
                ("v62", "v59"), ("v62", "v58"), ("v62", "v57"), ("v62", "v56"),
                ("v62", "v61"), ("v62", "v62")]
    tasks = [(agents[a], a, agents[b], b, s, w, 24, 4)
             for a, b in matchups for s in range(4) for w in (False, True)]
    print(f"Running {len(tasks)} games...", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_single_game, tasks))
    by = {}
    for na, nb, seed, swap, ra, rb, route in results:
        by.setdefault((na, nb), []).append((seed, swap, ra, rb, route))
    for (na, nb), games in by.items():
        w = sum(1 for _, _, ra, rb, _ in games if ra > rb)
        t = sum(1 for _, _, ra, rb, _ in games if ra == rb)
        l = sum(1 for _, _, ra, rb, _ in games if ra < rb)
        aa = sum(ra for _, _, ra, _, _ in games) / len(games)
        ab = sum(rb for _, _, _, rb, _ in games) / len(games)
        print(f"{na} vs {nb}: {w}W-{t}T-{l}L avg {aa:,.0f} vs {ab:,.0f} ({aa-ab:+,.0f})", flush=True)
        for seed, swap, ra, rb, route in sorted(games):
            res = "WIN" if ra > rb else ("TIE" if ra == rb else "LOSS")
            print(f"  seed {seed} seat {1 if swap else 0} route={route}: {ra:,.0f} vs {rb:,.0f} ({ra-rb:+,.0f}) {res}", flush=True)
