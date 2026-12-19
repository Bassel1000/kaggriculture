"""Are engine weed spawns seat-symmetric under identical (PASS) play?"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 0


def 소화(obs):
    return {"farmer": ["PASS"], "hands": [], "market": []}


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": SEED,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([소화, 소화])
steps = env.steps


def weeds(t, p):
    s = steps[t][p]
    o = s["observation"] if isinstance(s, dict) else s.observation
    f = o["farms"][p]
    out = []
    for y, row in enumerate(f["tiles"]):
        for x, c in enumerate(row):
            if isinstance(c, dict) and c.get("kind") == "WEED":
                out.append((x, y))
    return sorted(out)


for t in [24, 48, 61, 72, 96, 200, 400]:
    w0, w1 = weeds(t, 0), weeds(t, 1)
    print(f"step {t}: seat0 weeds={w0} seat1 weeds={w1} {'SAME' if w0 == w1 else 'DIFFER'}")
