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
ag_boatlee = load(ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py", "boatlee")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 1, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
env.run([ag_v60, ag_boatlee])

prev_diff = 0
for s_idx, st in enumerate(env.steps):
    m0 = st[0].observation["farms"][0]["money"]
    m1 = st[1].observation["farms"][1]["money"]
    diff = m0 - m1
    if abs(diff - prev_diff) > 1.0:
        print(f"Step {s_idx} (Day {s_idx//24}, Hour {s_idx%24}): diff changed from {prev_diff:.0f} to {diff:.0f} (delta={diff-prev_diff:+.0f})")
        print("  P0 act:", st[0].action)
        print("  P1 act:", st[1].action)
        prev_diff = diff
