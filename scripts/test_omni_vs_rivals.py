import json
import kaggle_environments
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent

def run_game(args):
    import sys, pathlib
    ROOT = pathlib.Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(ROOT))
    import kaggle_environments
    import importlib.util

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["agent", "kaggle_submission_agent"]:
            if hasattr(mod, attr):
                return getattr(mod, attr)
        raise ValueError(f"No agent in {path}")

    a_path, b_path, seed, swap = args
    ag_a = load(a_path, "ag_a")
    ag_b = load(b_path, "ag_b")
    
    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    
    p0, p1 = (ag_b, ag_a) if swap else (ag_a, ag_b)
    env.run([p0, p1])
    ra = env.steps[-1][1 if swap else 0].reward or 0
    rb = env.steps[-1][0 if swap else 1].reward or 0
    return seed, swap, ra, rb

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "rivals"))
    from rivals.ab_test import build as build_tape
    omni_py = ROOT / "build" / "_omni_sheep_test.py"
    build_tape(str(ROOT / "rivals" / "schedules" / "omni_sheep.json"), str(omni_py))
    
    boatlee_py = ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py"
    c95_py = ROOT / "rivals" / "kernels" / "c95_main.py"
    
    for opp_name, opp_py in [("boatlee", boatlee_py), ("c95", c95_py)]:
        tasks = [(omni_py, opp_py, s, swap) for s in range(2) for swap in (False, True)]
        with ProcessPoolExecutor(max_workers=4) as ex:
            res = list(ex.map(run_game, tasks))
        w = sum(1 for _, _, ra, rb in res if ra > rb)
        l = sum(1 for _, _, ra, rb in res if ra < rb)
        t = len(res) - w - l
        avg_a = sum(ra for _, _, ra, _ in res) / len(res)
        avg_b = sum(rb for _, _, _, rb in res) / len(res)
        print(f"omni_sheep vs {opp_name:8s}: {w}W - {t}T - {l}L | Avg: ${avg_a:,.0f} vs ${avg_b:,.0f} (Margin: {avg_a - avg_b:+,.0f})")
