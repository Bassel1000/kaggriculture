import kaggle_environments, json, importlib.util, pathlib

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")
def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

v53 = load_agent(ROOT / "build" / "main_v53.py", "v53")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0}, debug=True)
env.reset()

for step in range(25):
    obs0 = env.state[0].observation
    act0 = v53(obs0, env.configuration)
    env.step([act0, ["PASS"]])
    p0 = env.state[0]
    money = p0.observation.get("farms", [{}])[0].get("money", 0)
    market_inv = p0.observation.get("market", {}).get("inventory", {})
    shed = p0.observation.get("private", {}).get("shed", {})
    print(f"step {step}: money={money} shed={shed} mkt_act={act0.get('market')} hands={len(act0.get('hands', []))}")
