import kaggle_environments, pathlib, importlib.util

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "agent"]:
        if hasattr(mod, attr):
            return getattr(mod, attr), mod
    raise ValueError()

ag_boat, mod_boat = load(ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py", "boatlee")

for seed in range(4):
    env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=True)
    env.reset()
    state = env.state
    # Run 1 step to see step 0 / 1
    act0 = ag_boat(state[0].observation, env.configuration)
    act1 = ag_boat(state[1].observation, env.configuration)
    
    # Check what route variables are set in mod_boat
    route_var = getattr(mod_boat, "_ROUTE", None)
    print(f"Seed {seed}: _ROUTE in mod_boat={route_var}")
    print(f"  P0 act0 farmer={act0.get('farmer')} market={act0.get('market')}")
    print(f"  P1 act1 farmer={act1.get('farmer')} market={act1.get('market')}")
