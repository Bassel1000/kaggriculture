"""Count field ops (FERTILIZE/WATER/HARVEST/FEED/CARE/DIG/PLANT) + wheat yield
per harvest for an agent vs pass, seed 0. Usage: debug_ops.py <agent_path>."""
import importlib.util
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

APATH = sys.argv[1]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent


ag = load(APATH, "ops")
ops = Counter()
wheat_harvest_units = []


def spy(obs):
    a = ag(obs)
    for op in [a.get("farmer")] + list(a.get("hands") or []):
        if isinstance(op, list) and op:
            ops[op[0]] += 1
    return a


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([spy, "pass"])
steps = env.steps


def rew(p):
    s = steps[-1][p]
    r = s["reward"] if isinstance(s, dict) else s.reward
    return float(r or 0)


# wheat yield per HARVEST: diff shed+inv wheat around harvest-heavy days (approx:
# track max yield_units seen on harvested tiles is overkill; use shed wheat inflow)
print(f"final: agent=${rew(0):,.0f} pass=${rew(1):,.0f}")
print("op counts:", dict(ops))
