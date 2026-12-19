import importlib.util, pathlib, json, copy, sys, os
import kaggle_environments

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

def make_schedule_agent(sched_path):
    sched = json.load(open(sched_path))
    def ag(obs, config=None):
        try:
            day = int(obs.get("day", 0) or 0)
            hour = int(obs.get("hour", 0) or 0)
            raw = obs.get("step", None)
            step = int(raw) if raw is not None else (day * 24 + hour)
            server = raw is None
            idx = min(step + 1 if server else step, len(sched) - 1)
            base = copy.deepcopy(sched[idx] or {})
            if server and step == 0:
                opening = sched[0] or {}
                merged = [list(o) for o in (opening.get("market") or [])]
                for o in (base.get("market") or []):
                    if len(merged) >= 10: break
                    merged.append(list(o))
                base["market"] = merged[:10]
            seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
            farm = (obs.get("farms", []) or [{}])[seat]
            n = len(farm.get("hands", []) or [])
            hands = list(base.get("hands") or [])
            if len(hands) < n: hands += [["PASS"]] * (n - len(hands))
            base["hands"] = hands[:n]
            return {"farmer": list(base.get("farmer") or ["PASS"]), "hands": [list(h or ["PASS"]) for h in (base.get("hands") or [])], "market": [list(o) for o in (base.get("market") or [])][:10]}
        except Exception:
            return {"farmer": ["PASS"], "hands": [], "market": []}
    return ag

def run_match(a, b, a_name, b_name, seeds=4, center_interval=24, shop_interval=4, starter=False):
    rows = []
    wins = [0, 0]; ties = 0
    margins = []
    for seed in range(seeds):
        for swap in (False, True):
            cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": center_interval, "townShopSellInterval": shop_interval}
            env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
            if starter:
                if swap:
                    env.run([b, a])
                    ra = env.steps[-1][1].reward; rb = env.steps[-1][0].reward
                else:
                    env.run([a, b])
                    ra = env.steps[-1][0].reward; rb = env.steps[-1][1].reward
            else:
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

def main():
    v54 = load_agent(ROOT / "build" / "main_v54.py", "v54")
    v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")
    v52 = load_agent(ROOT / "build" / "main_v52.py", "v52")
    c95 = load_agent(ROOT / "rivals" / "kernels" / "c95_main.py", "c95")
    c94 = load_agent(ROOT / "rivals" / "kernels" / "c94_main.py", "c94")
    v27 = load_agent(ROOT / "rivals" / "kernels" / "v27_main.py", "v27")
    lug_pure = make_schedule_agent(ROOT / "rivals" / "lugovoy_schedule.json")
    
    print("=== BENCHMARKING v54 PRODUCTION AGENT (seeds=4, 8 games per opponent) ===", flush=True)
    
    res = run_match(v54, "starter", "v54", "starter", seeds=4, starter=True)
    print(f"vs Starter:      avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)
    
    res = run_match(v54, lug_pure, "v54", "lug_pure", seeds=4)
    print(f"vs Lug Pure:     avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, v53, "v54", "v53", seeds=4)
    print(f"vs v53 (sub):    avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, v52, "v54", "v52", seeds=4)
    print(f"vs v52 (sub):    avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, c95, "v54", "c95", seeds=4)
    print(f"vs C95 Kernel:   avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, c94, "v54", "c94", seeds=4)
    print(f"vs C94 Kernel:   avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, v27, "v54", "v27", seeds=4)
    print(f"vs V27 Kernel:   avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

    res = run_match(v54, v54, "v54", "v54_mirror", seeds=4)
    print(f"vs v54 Mirror:   avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin: {res['avg_margin']:>+8,.0f} | Record: {res['wins'][0]}-{res['wins'][1]}-{res['ties']}", flush=True)

if __name__ == "__main__":
    main()
