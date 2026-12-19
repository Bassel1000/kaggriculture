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

for s_idx in range(len(env.steps)):
    t0 = env.steps[s_idx][0].observation["farms"][0]["tiles"][3][4]
    t1 = env.steps[s_idx][1].observation["farms"][1]["tiles"][3][4]
    if t0 != t1:
        print(f"SHEEP (4,3) diverged at step {s_idx} (Day {s_idx//24}, Hour {s_idx%24})!")
        print("P0 tile:", t0)
        print("P1 tile:", t1)
        # Look at the previous step
        prev = env.steps[s_idx - 1]
        print("Previous step actions:")
        print("  P0 act:", prev[0].action)
        print("  P1 act:", prev[1].action)
        break
