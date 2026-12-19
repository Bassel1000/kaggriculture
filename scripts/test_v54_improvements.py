import importlib.util, pathlib, json, copy, sys, os
import kaggle_environments

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

def build_variant(b85_sched, fert_cap=12, fert_min_p=65, front_h=2, press_val=95):
    src = open(ROOT / "scripts" / "build_v53.py", encoding="utf-8").read()
    wrapper = src.split('WRAPPER = \'\'\'', 1)[1].split("'''\n\nout = WRAPPER", 1)[0]
    wrapper = wrapper.replace("@@LUG@@", b85_sched)
    
    # Custom modifications
    wrapper = wrapper.replace('PRESS = 99', f'PRESS = {press_val}')
    wrapper = wrapper.replace('FRONT_H = 1', f'FRONT_H = {front_h}')
    wrapper = wrapper.replace(
        'DAY_CAP = {"MILK": 15, "STRAWBERRY": 20, "MELON": 12, "WOOL": 18}',
        f'DAY_CAP = {{"MILK": 16, "STRAWBERRY": 22, "MELON": 12, "WOOL": 18, "FERTILIZER": {fert_cap}}}'
    )
    
    tmp_path = ROOT / "rivals" / f"_tmp_v54_{fert_cap}_{fert_min_p}_{press_val}.py"
    open(tmp_path, "w", encoding="utf-8").write(wrapper)
    compile(wrapper, str(tmp_path), "exec")
    return load_agent(tmp_path, "test_v54")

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
    stan_sched = json.load(open(ROOT / "rivals" / "schedules" / "stanislav_cow.json"))
    import base64, zlib
    raw = json.dumps(stan_sched, separators=(",", ":")).encode("utf-8")
    b85 = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
    
    v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")
    c95 = load_agent(ROOT / "rivals" / "kernels" / "c95_main.py", "c95")
    
    # Test combinations of parameters
    for fert_cap in [12, 20]:
        for press in [90, 95, 99]:
            agent = build_variant(b85, fert_cap=fert_cap, press_val=press)
            res_starter = run_h2h(agent, "starter", seeds=2)
            res_v53 = run_h2h(agent, v53, seeds=2)
            res_c95 = run_h2h(agent, c95, seeds=2)
            print(f"fert_cap={fert_cap:2d} press={press:2d} | vs Starter: {res_starter['avg_a']:>7,.0f} | vs v53: {res_v53['wins'][0]}-{res_v53['wins'][1]}-{res_v53['ties']} ({res_v53['margin']:>+6,.0f}) | vs c95: {res_c95['wins'][0]}-{res_c95['wins'][1]}-{res_c95['ties']} ({res_c95['margin']:>+6,.0f})", flush=True)

if __name__ == "__main__":
    main()
