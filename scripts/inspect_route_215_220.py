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
for step in range(225):
    obs0 = env.state[0].observation
    obs1 = env.state[1].observation
    act0 = ag_v60(obs0, cfg)
    act1 = ag_v60(obs1, cfg)
    if step in range(215, 221):
        print(f"\nStep {step}:")
        print(f"  P0 route: {mod._ROUTE.get(0)}, market_overlay: {mod._MARKET_OVERLAY.get(0)}, prev_opp_money: {mod._PREVIOUS_OPPONENT_MONEY.get(0)}")
        print(f"  P1 route: {mod._ROUTE.get(1)}, market_overlay: {mod._MARKET_OVERLAY.get(1)}, prev_opp_money: {mod._PREVIOUS_OPPONENT_MONEY.get(1)}")
        print(f"  act0: {act0}")
        print(f"  act1: {act1}")
    env.step([act0, act1])
