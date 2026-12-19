import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
        if hasattr(mod, attr):
            return getattr(mod, attr), mod
    raise ValueError(f"No agent in {path}")

ag_v60, mod = load(ROOT / "build" / "main.py", "v60")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=True)

env.reset()
for step in range(122):
    obs0 = env.state[0].observation
    obs1 = env.state[1].observation
    if step == 120:
        print("=== STEP 120 INSPECTION ===")
        m0 = mod._call(mod._MOON, obs0, cfg)
        u0 = mod._call(mod._MUNIB_FR, obs0, cfg)
        print("Seat 0 moon action:", m0)
        print("Seat 0 munib action:", u0)
        print("Seat 0 moon != munib?", m0 != u0)
        
        m1 = mod._call(mod._MOON, obs1, cfg)
        u1 = mod._call(mod._MUNIB_FR, obs1, cfg)
        print("Seat 1 moon action:", m1)
        print("Seat 1 munib action:", u1)
        print("Seat 1 moon != munib?", m1 != u1)
    act0 = ag_v60(obs0, cfg)
    act1 = ag_v60(obs1, cfg)
    env.step([act0, act1])
