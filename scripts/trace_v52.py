import kaggle_environments, json, importlib.util, pathlib

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")
def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

v52 = load_agent(ROOT / "build" / "main_v52.py", "v52")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0}, debug=True)
env.reset()

for step in range(720):
    obs0 = env.state[0].observation
    act52 = v52(obs0, env.configuration)
    env.step([act52, ["PASS"]])
    p0 = env.state[0]
    money = p0.observation.get("farms", [{}])[0].get("money", 0)
    shed = p0.observation.get("private", {}).get("shed", {})
    mkt = act52.get('market', [])
    sells = [o for o in mkt if o[0] == 'SELL']
    if sells or step % 24 == 0:
        print(f"step {step:3d} (day {step//24:2d} h {step%24:2d}): money={money:8.0f} shed_load={sum(shed.values()):3d} sells={sells}")
