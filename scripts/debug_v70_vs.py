"""Debug v70proto vs v68b seed 0: herd/shed/prices/money per day + opp herd."""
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
    return mod.agent


a = load(ROOT / "build" / "main_v70proto.py", "v70x")
b = load(ROOT / "build" / "main_v68b.py", "v68x")
env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([a, b])
steps = env.steps


def obs(t, p):
    s = steps[t][p]
    return s["observation"] if isinstance(s, dict) else s.observation


def rew(p):
    s = steps[-1][p]
    r = s["reward"] if isinstance(s, dict) else s.reward
    return float(r or 0)


def herd(f):
    cw = sh = 0
    for row in f["tiles"]:
        for c in row:
            if isinstance(c, dict) and "animal" in c:
                if c.get("animal") == "COW":
                    cw += 1
                elif c.get("animal") == "SHEEP":
                    sh += 1
    return cw, sh


print(f"final: proto=${rew(0):,.0f} v68b=${rew(1):,.0f}")
print("day | p_money o_money | p_herd o_herd | p_shedTot W M Wo | whPlants seeds hands | prices M Wo Wh St | shops")
for d in range(30):
    t = min(d * 24 + 12, len(steps) - 1)
    o = obs(t, 0)
    mf, of = o["farms"][0], o["farms"][1]
    sh = o["private"]["shed"]
    pr = o["market"]["prices"]
    tot = sum(int(v) for v in sh.values() if isinstance(v, (int, float)) and v > 0)
    whp = sum(1 for row in mf["tiles"] for c in row
              if isinstance(c, dict) and c.get("kind") == "PLANT" and c.get("crop") == "WHEAT")
    print(f"{d:3d} | ${mf['money']:8,.0f} ${of['money']:8,.0f} | {herd(mf)} {herd(of)} | "
          f"tot{tot:3d} W{int(sh.get('WHEAT',0)):3d} M{int(sh.get('MILK',0)):3d} "
          f"Wo{int(sh.get('WOOL',0)):3d} F{int(sh.get('FERTILIZER',0)):3d} | "
          f"whp{whp:2d} sd{int(o['private']['seeds'].get('WHEAT',0)):2d} h{len(mf['hands']):2d} | "
          f"m{pr.get('MILK'):3d} w{pr.get('WOOL'):3d} wh{pr.get('WHEAT'):3d} "
          f"st{pr.get('STRAWBERRY'):3d} | {len(o['town']['unlocked_shops'])}")
