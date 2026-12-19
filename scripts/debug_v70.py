"""Debug v70proto: per-day money/herd/shed/prices vs pass bot, seed 0."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

APATH = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "build" / "main_v70proto.py")


def load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent


ag = load(APATH, "dbg")
env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([ag, "pass"])
steps = env.steps


def obs(t, p):
    s = steps[t][p]
    return s["observation"] if isinstance(s, dict) else s.observation


def rew(p):
    s = steps[-1][p]
    r = s["reward"] if isinstance(s, dict) else s.reward
    return float(r or 0)


print(f"final: proto=${rew(0):,.0f} pass=${rew(1):,.0f}")
print("day | money | cows sheep | wheat straw plants | hands past | shed(W,M,Wo,St,C,S,F) | milk wool wheat straw px")
for d in range(30):
    t = min(d * 24 + 12, len(steps) - 1)  # midday: feeding should be done
    o = obs(t, 0)
    f = o["farms"][0]
    priv = o["private"]
    shed = priv["shed"]
    cw = sh = wh = unfed = stw = 0
    past = 0
    for row in f["tiles"]:
        for c in row:
            if isinstance(c, dict) and "animal" in c:
                if c.get("animal") == "COW":
                    cw += 1
                elif c.get("animal") == "SHEEP":
                    sh += 1
                if not c.get("fed_today"):
                    unfed += 1
            elif isinstance(c, dict) and c.get("kind") == "PLANT":
                if c.get("crop") == "WHEAT":
                    wh += 1
                elif c.get("crop") == "STRAWBERRY":
                    stw += 1
            elif isinstance(c, dict) and c.get("kind") == "PASTURE":
                past += 1
    mkt = o["market"]["prices"]
    nq = f.get("unlocked_quadrants", "?")
    t50 = f["tiles"][0][5]
    t50s = ("weed" if isinstance(t50, dict) and t50.get("kind") == "WEED" else
            ("plant:" + str(t50.get("crop")) if isinstance(t50, dict) and t50.get("kind") == "PLANT" else
             ("past" if isinstance(t50, dict) and "animal" in t50 else
              ("empP" if isinstance(t50, dict) and t50.get("kind") == "PASTURE" else str(t50)))))
    print(f"{d:3d} | ${f['money']:8,.0f} | {cw:2d}C {sh:2d}S unfed{unfed:2d} | wh{wh:3d} st{stw:3d} | "
          f"h{len(f['hands']):2d} p{past:2d} | "
          f"W{int(shed.get('WHEAT',0)):3d} M{int(shed.get('MILK',0)):3d} "
          f"Wo{int(shed.get('WOOL',0)):3d} St{int(shed.get('STRAWBERRY',0)):3d} "
          f"C{int(shed.get('COW',0)):2d} S{int(shed.get('SHEEP',0)):2d} "
          f"F{int(shed.get('FERTILIZER',0)):3d} sdW{int(priv['seeds'].get('WHEAT',0)):2d} "
          f"sdS{int(priv['seeds'].get('STRAWBERRY',0)):2d} | nq{nq} (5,0)={t50s} | "
          f"m{mkt.get('MILK')} w{mkt.get('WOOL')} wh{mkt.get('WHEAT')} st{mkt.get('STRAWBERRY')}")
