"""Step-by-step trace: what v70proto orders vs what the engine does (seed 0)."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = load(ROOT / "build" / "main_v70proto.py", "v70trace")
calls = []
orig = P.agent


def spy(obs):
    try:
        step = P._step_of(obs)
    except Exception:
        step = "?"
    a = orig(obs)
    if isinstance(step, int) and step < 12:
        f = obs["farms"][obs["player"]] if isinstance(obs, dict) else None
        pos = f["farmer"] if f else "?"
        calls.append((step, pos, a))
    return a


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([spy, "pass"])
for step, pos, a in calls:
    print(f"step {step}: farmer@{pos} -> farmer={a.get('farmer')} hands={a.get('hands')[:6]} market={a.get('market')}")
# where is the farmer at step 12?
last = env.steps[11][0]
o = last["observation"] if isinstance(last, dict) else last.observation
print("farmer@12:", o["farms"][0]["farmer"], "hands:", o["farms"][0]["hands"])
print("tiles (4,4):", o["farms"][0]["tiles"][4][4], " (3,4):", o["farms"][0]["tiles"][4][3])
print("shed:", o["private"]["shed"], "seeds:", o["private"]["seeds"])
