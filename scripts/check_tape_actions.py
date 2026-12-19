import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

mod = load(ROOT / "rivals" / "decoded_payloads" / "moon.py", "moon")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
env.reset()
obs0 = env.state[0].observation

actions = mod._kawa_actions(obs0)
for s in range(210, 218):
    print(f"Step {s} tape action:")
    print("  farmer:", actions[s].get("farmer"))
    print("  market:", actions[s].get("market"))
