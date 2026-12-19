import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kaggle_environments
import build.main_v64 as v64
import build.main_v65 as v65

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 1, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=True)
env.run([v65.agent, v64.agent])

print(f"End Rewards: v65=${env.steps[-1][0].reward:,.0f} vs v64=${env.steps[-1][1].reward:,.0f}")

diffs = []
for s in range(len(env.steps)):
    a0 = env.steps[s][0].action or {}
    a1 = env.steps[s][1].action or {}
    m0 = a0.get('market', [])
    m1 = a1.get('market', [])
    if m0 != m1:
        diffs.append((s, m0, m1))

print(f"Total market action diffs: {len(diffs)}")
for s, m0, m1 in diffs:
    px = (env.steps[s][0].observation.get('market') or {}).get('prices') or {}
    print(f"Step {s:3d} | Milk Px=${px.get('MILK', 0)} Wheat Px=${px.get('WHEAT', 0)} Wool Px=${px.get('WOOL', 0)}")
    print(f"   v65: {m0}")
    print(f"   v64: {m1}")
