import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kaggle_environments
import build.main_v65 as v65

env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0}, debug=False)
env.run([v65.agent, v65.agent])

for s in range(len(env.steps)):
    a0 = env.steps[s][0].action or {}
    m0 = a0.get('market', [])
    for o in m0:
        if isinstance(o, (list, tuple)) and len(o) >= 2 and o[1] == 'WOOL':
            obs0 = env.steps[s][0].observation
            shed0 = (obs0.get('private') or {}).get('shed', {})
            px = (obs0.get('market') or {}).get('prices', {})
            w_px = px.get('WOOL')
            w_shed = shed0.get('WOOL')
            print(f"Step {s:3d} (D{s//24:02d} H{s%24:02d}): {o} | Wool Px: {w_px} | Shed Wool: {w_shed}")
