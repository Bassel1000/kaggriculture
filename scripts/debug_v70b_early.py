"""Early-game market trace for v70b: who buys straw seeds day 0? when land?"""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

APATH = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "build" / "main_v70b_straw.py")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent


ag = load(APATH, "early")


def _gg(o, k, d=None):
    if isinstance(o, dict):
        return o.get(k, d)
    return getattr(o, k, d)


CALLS = []


def spy(obs):
    a = ag(obs)
    try:
        s = _gg(obs, "step", None)
        d = (int(s) // 24) if s is not None else -1
        f = (_gg(obs, "farms", []) or [])[_gg(obs, "player", 0) or 0]
        CALLS.append((d, _gg(f, "money", "?"), _gg(f, "unlocked_quadrants", "?"),
                      list(a.get("market") or [])))
    except Exception:
        pass
    return a


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": 0,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([spy, "pass"])
for d, m, nq, mk in CALLS:
    if isinstance(d, int) and d <= 17 and mk:
        print(f"day {d} money {m} nq {nq} market {mk}", flush=True)
