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

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)

# Run v60 as Player 0, Boatlee as Player 1
env.run([ag_v60, ag_boatlee])

print("Game Over!")
print("v60 (P0) Reward:", env.steps[-1][0].reward)
print("boatlee (P1) Reward:", env.steps[-1][1].reward)
print("Delta:", (env.steps[-1][0].reward or 0) - (env.steps[-1][1].reward or 0))

# Find first step where action diverged
for step_idx, step in enumerate(env.steps):
    a0 = step[0].action
    a1 = step[1].action
    if a0 != a1:
        print(f"\nAction diverged at step {step_idx}:")
        print("  P0 (v60):", a0)
        print("  P1 (boatlee):", a1)
        break

# Find first step where money diverged
for step_idx, step in enumerate(env.steps):
    m0 = step[0].observation["farms"][0]["money"]
    m1 = step[1].observation["farms"][1]["money"]
    if abs(m0 - m1) > 0.01:
        print(f"\nMoney diverged at step {step_idx}:")
        print(f"  P0 money: {m0}, P1 money: {m1}, diff: {m0 - m1}")
        break
