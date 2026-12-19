import importlib.util, pathlib, json, copy, statistics
import kaggle_environments

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

def run_match(a, b, a_name, b_name, seeds=3, center_interval=24, shop_interval=4):
    rows = []
    wins = [0, 0]; ties = 0
    margins = []
    for seed in range(seeds):
        for swap in (False, True):
            cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": center_interval, "townShopSellInterval": shop_interval}
            env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
            if swap:
                env.run([b, a])
                ra = env.steps[-1][1].reward; rb = env.steps[-1][0].reward
            else:
                env.run([a, b])
                ra = env.steps[-1][0].reward; rb = env.steps[-1][1].reward
            if ra > rb: wins[0] += 1
            elif rb > ra: wins[1] += 1
            else: ties += 1
            margins.append(ra - rb)
            rows.append((seed, swap, ra, rb))
    n = len(rows)
    avg_a = sum(r[2] for r in rows) / n
    avg_b = sum(r[3] for r in rows) / n
    avg_m = sum(margins) / n if margins else 0
    return {"wins": wins, "ties": ties, "avg_a": avg_a, "avg_b": avg_b, "avg_margin": avg_m}

if __name__ == "__main__":
    v52 = load_agent(ROOT / "build" / "main_v52.py", "v52")
    v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")
    c95 = load_agent(ROOT / "rivals" / "kernels" / "c95_main.py", "c95")
    
    print("v53 vs c95:", run_match(v53, c95, "v53", "c95", seeds=3))
    print("v52 vs c95:", run_match(v52, c95, "v52", "c95", seeds=3))
    print("v53 vs v52:", run_match(v53, v52, "v53", "v52", seeds=4))
