"""Mirror determinism: capture per-seat action streams (proto vs proto, seed 0),
find first divergence step and print both sides' obs/actions there."""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 0
NSTEPS = int(sys.argv[2]) if len(sys.argv) > 2 else 120
PATH = str(ROOT / "build" / "main_v70c_labor.py")
FULL = "--full" in sys.argv


def load(name):
    spec = importlib.util.spec_from_file_location(name, PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m0, m1 = load("m0"), load("m1")
streams = {0: [], 1: []}


def wrap(mod, seat):
    def fn(obs):
        a = mod.agent(obs)
        try:
            st = mod._step_of(obs)
        except Exception:
            st = "?"
        streams[seat].append((st, json.dumps(a, sort_keys=True)))
        return a
    return fn


env = kaggle_environments.make(
    "kaggriculture",
    configuration={"episodeSteps": 720, "seed": SEED,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4},
    debug=False)
env.run([wrap(m0, 0), wrap(m1, 1)])
s0, s1 = streams[0], streams[1]
print(f"stream lens: {len(s0)} {len(s1)}")
n = min(len(s0), len(s1), NSTEPS)
div = None
for i in range(n):
    if s0[i] != s1[i]:
        div = i
        break
if div is None:
    print(f"IDENTICAL first {n} steps")
else:
    print(f"FIRST DIVERGENCE at call {div}: step s0={s0[div][0]} s1={s1[div][0]}")
    print(f"  seat0: {s0[div][1][:500]}")
    print(f"  seat1: {s1[div][1][:500]}")
    for j in range(max(0, div - 2), div):
        tag = "SAME " if s0[j] == s1[j] else "DIFF "
        print(f"  [{tag}] call {j}: {s0[j][1][:200]}")
if FULL:
    tot = sum(1 for a, b in zip(s0, s1) if a != b)
    run = best = 0
    for a, b in zip(s0, s1):
        run = 0 if a != b else run + 1
        best = max(best, run)
    print(f"DIVERGED calls: {tot}/{len(s0)}; longest identical run: {best}")
