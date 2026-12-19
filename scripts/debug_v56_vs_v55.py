import kaggle_environments
import importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "agent")

ag_56 = load("build/main_v56.py", "v56")
ag_55 = load("build/main_v55.py", "v55")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0})
steps = env.run([ag_56, ag_55])

print(f"Final rewards: v56 (Seat 0) = ${steps[-1][0].reward:,.0f} | v55 (Seat 1) = ${steps[-1][1].reward:,.0f} | Diff: ${steps[-1][0].reward - steps[-1][1].reward:+,.0f}")

# Find where money diverged
for st in range(1, len(steps)):
    m0 = steps[st][0]["observation"]["farms"][0]["money"]
    m1 = steps[st][1]["observation"]["farms"][1]["money"]
    m0_prev = steps[st-1][0]["observation"]["farms"][0]["money"]
    m1_prev = steps[st-1][1]["observation"]["farms"][1]["money"]
    d0 = m0 - m0_prev
    d1 = m1 - m1_prev
    if d0 != d1:
        a0 = steps[st-1][0].get("action", {}).get("market", [])
        a1 = steps[st-1][1].get("action", {}).get("market", [])
        print(f"Step {st-1:3d} (D{(st-1)//24:2d} H{(st-1)%24:2d}): d0={d0:+7.1f} d1={d1:+7.1f} | diff={d0-d1:+7.1f} | cum_diff={m0-m1:+7.1f}")
        print(f"   v56 mkt: {a0}")
        print(f"   v55 mkt: {a1}")

