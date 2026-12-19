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

for seed in (0, 1):
    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    env.run([ag_v60, ag_boatlee])
    
    st210 = env.steps[210]
    st211 = env.steps[211]
    
    p0_f = st211[0].observation["farms"][0]
    p1_f = st211[1].observation["farms"][1]
    
    fx0, fy0 = p0_f["farmer"]
    fx1, fy1 = p1_f["farmer"]
    
    print(f"\n--- Seed {seed} Step 211 ---")
    print(f"P0 farmer pos: ({fx0},{fy0}), tile in obs: {p0_f['tiles'][fy0][fx0]}")
    print(f"P1 farmer pos: ({fx1},{fy1}), tile in obs: {p1_f['tiles'][fy1][fx1]}")
    print("P0 action at 211:", st211[0].action)
    print("P1 action at 211:", st211[1].action)
