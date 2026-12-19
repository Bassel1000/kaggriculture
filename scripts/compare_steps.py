import kaggle_environments, json, importlib.util, pathlib

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")
def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

v52 = load_agent(ROOT / "build" / "main_v52.py", "v52")
v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0}, debug=True)
env.reset()

for step in range(26):
    obs0 = env.state[0].observation
    act52 = v52(obs0, env.configuration)
    act53 = v53(obs0, env.configuration)
    print(f"step {step}: v52_mkt={act52.get('market')} | v53_mkt={act53.get('market')}")
    env.step([act52, ["PASS"]])
