import kaggle_environments, importlib.util

spec_57 = importlib.util.spec_from_file_location('v57', 'build/main_v57.py')
m57 = importlib.util.module_from_spec(spec_57); spec_57.loader.exec_module(m57)

spec_b = importlib.util.spec_from_file_location('boatlee', 'rivals/boatlee/boatlee_v21_decoded.py')
mb = importlib.util.module_from_spec(spec_b); spec_b.loader.exec_module(mb)

env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0, 'townCenterSellInterval': 24, 'townShopSellInterval': 4})
steps = env.run([m57.agent, mb.agent])

print("Final: v57 =", steps[-1][0].reward, "| Boatlee =", steps[-1][1].reward)

# Find where Boatlee gained money over v57
for st in range(1, len(steps)):
    m0 = steps[st][0]["observation"]["farms"][0]["money"]
    m1 = steps[st][1]["observation"]["farms"][1]["money"]
    m0_prev = steps[st-1][0]["observation"]["farms"][0]["money"]
    m1_prev = steps[st-1][1]["observation"]["farms"][1]["money"]
    d0 = m0 - m0_prev
    d1 = m1 - m1_prev
    if abs(d0 - d1) > 200:
        a0 = steps[st-1][0].get("action", {}).get("market", [])
        a1 = steps[st-1][1].get("action", {}).get("market", [])
        print(f"Step {st-1:3d} (D{(st-1)//24:2d} H{(st-1)%24:2d}): d0={d0:+7.0f} d1={d1:+7.0f} | diff={d0-d1:+7.0f} | cum_diff={m0-m1:+7.0f}")
        print("  v57 mkt:", a0)
        print("  B   mkt:", a1)
