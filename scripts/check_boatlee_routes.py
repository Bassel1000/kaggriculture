import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

boatlee = load(ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py", "boatlee")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
env.reset()

for s in range(220):
    obs0 = env.state[0].observation
    obs1 = env.state[1].observation
    act0 = boatlee.agent(obs0, cfg)
    act1 = boatlee.agent(obs1, cfg)
    for seat in (0, 1):
        if boatlee._ROUTE_SELECTION[seat]["step"] == s:
            print(f"Step {s}: Seat {seat} selected route {boatlee._ROUTE[seat]}")
    env.step([act0, act1])
