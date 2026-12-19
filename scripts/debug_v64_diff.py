import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kaggle_environments
import build.main_v63 as v63
import build.main_v64 as v64

# Let's inspect step-by-step actions and prices on Seed 0 (Seat 0 v64 vs Seat 1 v63)
env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=True)
env.run([v64.agent, v63.agent])

print(f"End Rewards: v64=${env.steps[-1][0].reward:,.0f} vs v63=${env.steps[-1][1].reward:,.0f}")

# Check where actions differed
diffs = []
for s in range(len(env.steps)):
    a0 = env.steps[s][0].action or {}
    a1 = env.steps[s][1].action or {}
    # Also check what v64 did vs what v63 did on the same step
    m0 = a0.get('market', [])
    m1 = a1.get('market', [])
    if m0 != m1:
        diffs.append((s, m0, m1))

print(f"Total market action diffs: {len(diffs)}")
for s, m0, m1 in diffs[:25]:
    px = (env.steps[s][0].observation.get('market') or {}).get('prices') or {}
    print(f"Step {s:3d} | Milk Px=${px.get('MILK', 0)} Wheat Px=${px.get('WHEAT', 0)} Wool Px=${px.get('WOOL', 0)}")
    print(f"   v64 Market: {m0}")
    print(f"   v63 Market: {m1}")
