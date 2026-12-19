import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kaggle_environments
import build.main_v65 as v65

env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 165, 'seed': 0}, debug=False)
env.run([v65.agent, v65.agent])

for s in range(150, 162):
    obs = env.steps[s][0].observation
    m0 = obs["farms"][0]["money"]
    m1 = obs["farms"][1]["money"]
    print(f"Step {s:3d}: P0 money={m0} | P1 money={m1} | Diff={m0 - m1}")
