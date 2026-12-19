"""Call v70proto internals on live step-3 obs and print the decision chain."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

P = importlib.util.module_from_spec(
    importlib.util.spec_from_file_location("v70u", str(ROOT / "build" / "main_v70proto.py")))
importlib.util.spec_from_file_location("v70u", str(ROOT / "build" / "main_v70proto.py")).loader.exec_module(P)

captured = {}


def spy(obs):
    s = P._step_of(obs)
    if s == 3:
        captured["obs"] = {"player": obs["player"], "farms": obs["farms"],
                           "private": obs["private"], "market": obs["market"],
                           "town": obs["town"], "day": obs["day"], "hour": obs["hour"],
                           "step": 3}
    from copy import deepcopy
    return {"farmer": ["PASS"], "hands": [], "market": []}


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
# first drive with real agent for 3 steps to set up state? No -- need real play.
# Instead: play real agent, capture obs via wrapper chain.
P2 = importlib.util.module_from_spec(
    importlib.util.spec_from_file_location("v70r", str(ROOT / "build" / "main_v70proto.py")))
importlib.util.spec_from_file_location("v70r", str(ROOT / "build" / "main_v70proto.py")).loader.exec_module(P2)
real = P2.agent


def spy2(obs):
    s = P2._step_of(obs)
    if s == 3 and "obs" not in captured:
        import copy
        captured["obs"] = copy.deepcopy({"player": obs["player"], "farms": obs["farms"],
                                          "private": obs["private"], "market": obs["market"],
                                          "town": obs["town"], "day": obs["day"], "hour": obs["hour"],
                                          "step": 3})
    return real(obs)


env.run([spy2, "pass"])
o = captured["obs"]
seat = 0
farm = o["farms"][seat]
priv = o["private"]
print("farmer:", farm["farmer"], "hands:", farm["hands"])
print("tile(3,4):", farm["tiles"][4][3])
print("tile(4,4):", farm["tiles"][4][4])
cen = P._scan_farm(farm)
for k, v in cen.items():
    print(f"{k}: {[(x, y) for x, y, _t in v]}")
print("shed:", priv["shed"])
print("shed-adj farmer?", P._is_shed_adj(farm["farmer"]))
st = {"last": 2, "target": (7, 5), "locked_day": -1}
tgt = P._decide_target(st, o, seat, cen, 3)
print("tgt:", tgt)
claimed = set()
op = P._unit_op(0, list(farm["farmer"]), priv["inventories"][0], farm, cen, priv, o, 3, claimed, tgt)
print("farmer op:", op)
