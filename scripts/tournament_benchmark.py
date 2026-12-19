import importlib.util, pathlib, json, copy, sys, os
import kaggle_environments
import pandas as pd

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent_from_file(path, name):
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

def run_match(a, b, seeds=4):
    rows = []
    wins = [0, 0]; ties = 0
    for seed in range(seeds):
        for swap in (False, True):
            cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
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
            rows.append((ra, rb))
    n = len(rows)
    avg_a = sum(r[0] for r in rows) / n
    avg_b = sum(r[1] for r in rows) / n
    return {"wins": wins, "ties": ties, "avg_a": avg_a, "avg_b": avg_b, "margin": avg_a - avg_b}

def main():
    schedules = {
        "lugovoy": ROOT / "rivals" / "lugovoy_schedule.json",
        "stanislav_cow": ROOT / "rivals" / "schedules" / "stanislav_cow.json",
        "crop_dusta_s0_154k": ROOT / "rivals" / "schedules" / "crop_dusta_s0_154k.json",
        "crop_dusta_s1_145k": ROOT / "rivals" / "schedules" / "crop_dusta_s1_145k.json",
        "doubao_sheep": ROOT / "rivals" / "schedules" / "doubao_sheep.json",
        "omni_sheep": ROOT / "rivals" / "schedules" / "omni_sheep.json",
    }
    
    agents = {}
    for name, path in schedules.items():
        if path.exists():
            agents[name] = make_schedule_agent(path)
            
    agents["c95"] = load_agent_from_file(ROOT / "rivals" / "kernels" / "c95_main.py", "c95")
    agents["v53"] = load_agent_from_file(ROOT / "build" / "main_v53.py", "v53")
    
    names = list(agents.keys())
    matrix = {}
    print(f"Running tournament between {names} (seeds=4, 8 games per pair)...", flush=True)
    
    for n1 in names:
        matrix[n1] = {}
        for n2 in names:
            if n1 == n2:
                matrix[n1][n2] = "-"
                continue
            res = run_match(agents[n1], agents[n2], seeds=4)
            rec = f"{res['wins'][0]}-{res['wins'][1]}-{res['ties']}"
            margin = f"{res['margin']:+,.0f}"
            matrix[n1][n2] = f"{rec} ({margin})"
            print(f"{n1:18s} vs {n2:18s} : {rec:>8s} | Margin: {margin:>8s} | Avgs: {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f}", flush=True)

if __name__ == "__main__":
    main()
