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

# Inspect Seed 0: v60 vs v60
cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=True)
env.run([ag_v60, ag_v60])

print("Seed 0 v60 mirror final rewards:")
print("Seat 0:", env.steps[-1][0].reward)
print("Seat 1:", env.steps[-1][1].reward)

# Find when the rewards or money diverged
divergence_step = None
for s_idx, step in enumerate(env.steps):
    obs0 = step[0].observation
    f0 = (obs0.get("farms") or [{}])[0]
    f1 = (obs0.get("farms") or [{}])[1]
    m0 = f0.get("money", 0)
    m1 = f1.get("money", 0)
    if abs(m0 - m1) > 0.01:
        divergence_step = s_idx
        print(f"Money diverged at step {s_idx}: Seat 0 = {m0}, Seat 1 = {m1}, diff = {m0 - m1}")
        break

if divergence_step is not None:
    # Print steps around divergence
    start = max(0, divergence_step - 2)
    end = min(len(env.steps), divergence_step + 4)
    for s_idx in range(start, end):
        step = env.steps[s_idx]
        obs0 = step[0].observation
        m0 = (obs0.get("farms") or [{}])[0].get("money", 0)
        m1 = (obs0.get("farms") or [{}])[1].get("money", 0)
        act0 = step[0].action
        act1 = step[1].action
        print(f"\n--- Step {s_idx} ---")
        print(f"Seat 0 money: {m0}, action: {act0}")
        print(f"Seat 1 money: {m1}, action: {act1}")
        mkt_step = env.steps[s_idx][0].observation.get("market", {})
        print(f"Market prices: {mkt_step.get('prices')}")
