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

# Inspect step 312 and 313
step312 = env.steps[312]
step313 = env.steps[313]

print("=== STEP 312 Observations ===")
for pi in (0, 1):
    obs = step312[pi].observation
    print(f"Player {pi} money:", obs["farms"][pi]["money"])
    print(f"Player {pi} shed:", obs["private"]["shed"])
    print(f"Player {pi} inventories:", obs["private"]["inventories"])

print("\n=== STEP 313 Actions ===")
print("Player 0 action:", step313[0].action)
print("Player 1 action:", step313[1].action)

print("\n=== STEP 313 Result (State at 314) ===")
step314 = env.steps[314]
for pi in (0, 1):
    obs = step314[pi].observation
    print(f"Player {pi} money:", obs["farms"][pi]["money"])
    print(f"Player {pi} shed:", obs["private"]["shed"])
