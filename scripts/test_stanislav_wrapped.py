import importlib.util, pathlib, json, copy, sys, os
import kaggle_environments

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

def make_agent(sched_path, use_market_controller=True, front_run=True, weed_fix=True):
    sched = json.load(open(sched_path))
    import base64, zlib
    raw = json.dumps(sched, separators=(",", ":")).encode("utf-8")
    b85 = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
    
    # We can use the build template from build_v53.py
    src = open(ROOT / "scripts" / "build_v53.py", encoding="utf-8").read()
    wrapper_code = src.split('WRAPPER = \'\'\'', 1)[1].split("'''\n\nout = WRAPPER", 1)[0]
    wrapper_code = wrapper_code.replace("@@LUG@@", b85)
    
    tmp_path = ROOT / "rivals" / "_tmp_agent.py"
    open(tmp_path, "w", encoding="utf-8").write(wrapper_code)
    compile(wrapper_code, str(tmp_path), "exec")
    return load_agent(tmp_path, "test_agent")

def run_h2h(a, b, seeds=4):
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
    stan_sched = ROOT / "rivals" / "schedules" / "stanislav_cow.json"
    print("Building Stanislav with v53-style race market controller...", flush=True)
    stan_wrapped = make_agent(stan_sched)
    
    v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")
    c95 = load_agent(ROOT / "rivals" / "kernels" / "c95_main.py", "c95")
    
    print("\n--- BENCHMARKING STANISLAV WRAPPED ---", flush=True)
    res = run_h2h(stan_wrapped, "starter", seeds=4)
    print(f"vs Starter:   rec {res['wins'][0]}-{res['wins'][1]}-{res['ties']} | avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin = {res['margin']:>+8,.0f}", flush=True)
    
    res = run_h2h(stan_wrapped, v53, seeds=4)
    print(f"vs v53:       rec {res['wins'][0]}-{res['wins'][1]}-{res['ties']} | avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin = {res['margin']:>+8,.0f}", flush=True)
    
    res = run_h2h(stan_wrapped, c95, seeds=4)
    print(f"vs c95:       rec {res['wins'][0]}-{res['wins'][1]}-{res['ties']} | avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin = {res['margin']:>+8,.0f}", flush=True)

    res = run_h2h(stan_wrapped, stan_wrapped, seeds=4)
    print(f"vs Mirror:    rec {res['wins'][0]}-{res['wins'][1]}-{res['ties']} | avg {res['avg_a']:>8,.0f} vs {res['avg_b']:>8,.0f} | Margin = {res['margin']:>+8,.0f}", flush=True)

if __name__ == "__main__":
    main()
