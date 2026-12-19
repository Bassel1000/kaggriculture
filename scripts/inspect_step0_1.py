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
obs0 = env.state[0].observation
obs1 = env.state[1].observation
act0 = ag_v60(obs0, cfg)
act1 = ag_v60(obs1, cfg)
print("Step 0 action 0:", act0)
print("Step 0 action 1:", act1)

env.step([act0, act1])

obs0_1 = env.state[0].observation
obs1_1 = env.state[1].observation
print("\nStep 1 obs for P0:")
f0 = obs0_1["farms"][0]
f1 = obs0_1["farms"][1]
print("P0 money:", f0["money"], "hires:", f0.get("hires_today"))
print("P1 money:", f1["money"], "hires:", f1.get("hires_today"))

opp_farm = f1
opp_wheat = 0
opp_animals = 0
for row in opp_farm.get("tiles", []) or []:
    for t in row or []:
        if isinstance(t, dict):
            if t.get("crop") == "WHEAT": opp_wheat += 1
            if t.get("animal") in ("COW", "SHEEP", "GOOSE"): opp_animals += 1
print("For P0 observing P1: opp_wheat =", opp_wheat, "opp_animals =", opp_animals)

opp_farm_for_p1 = f0
opp_wheat_p1 = 0
opp_animals_p1 = 0
for row in opp_farm_for_p1.get("tiles", []) or []:
    for t in row or []:
        if isinstance(t, dict):
            if t.get("crop") == "WHEAT": opp_wheat_p1 += 1
            if t.get("animal") in ("COW", "SHEEP", "GOOSE"): opp_animals_p1 += 1
print("For P1 observing P0: opp_wheat =", opp_wheat_p1, "opp_animals =", opp_animals_p1)
