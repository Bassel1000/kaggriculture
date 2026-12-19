import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
        if hasattr(mod, attr):
            return getattr(mod, attr)
    raise ValueError(f"No agent in {path}")

ag_v60 = load(ROOT / "build" / "main.py", "v60")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=True)
env.run([ag_v60, ag_v60])

for s_idx, step in enumerate(env.steps):
    s0 = step[0].observation["private"]["shed"]
    s1 = step[1].observation["private"]["shed"]
    i0 = step[0].observation["private"]["inventories"]
    i1 = step[1].observation["private"]["inventories"]
    w0 = s0.get("WOOL", 0) + sum(inv.get("WOOL", 0) for inv in i0)
    w1 = s1.get("WOOL", 0) + sum(inv.get("WOOL", 0) for inv in i1)
    if w0 != w1:
        print(f"Total WOOL diverged at step {s_idx}: P0={w0}, P1={w1}")
        for t in range(max(0, s_idx - 3), min(len(env.steps), s_idx + 3)):
            st = env.steps[t]
            print(f"Step {t}:")
            print("  P0 act:", st[0].action)
            print("  P1 act:", st[1].action)
            p0_f = st[0].observation["farms"][0]
            p1_f = st[1].observation["farms"][1]
            print("  P0 tiles with sheep:")
            for r_idx, row in enumerate(p0_f["tiles"]):
                for c_idx, cell in enumerate(row):
                    if cell and cell.get("animal") == "SHEEP":
                        print(f"    ({c_idx},{r_idx}): yield={cell.get('yield_units')}, care={cell.get('care_bonus_units')}, fed={cell.get('fed_today')}, cared={cell.get('cared_today')}")
            print("  P1 tiles with sheep:")
            for r_idx, row in enumerate(p1_f["tiles"]):
                for c_idx, cell in enumerate(row):
                    if cell and cell.get("animal") == "SHEEP":
                        print(f"    ({c_idx},{r_idx}): yield={cell.get('yield_units')}, care={cell.get('care_bonus_units')}, fed={cell.get('fed_today')}, cared={cell.get('cared_today')}")
        break
