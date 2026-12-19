import json
import glob

files = sorted(glob.glob('rivals/replays/v63/episode-*-replay.json'))
print(f"Checking {len(files)} replays for anti-glut trigger condition...")

for path in files:
    eid = path.split('-')[1]
    data = json.load(open(path, encoding='utf-8'))
    steps = data.get('steps', [])
    
    triggers = []
    milk_min = 999
    wheat_max = 0
    
    for s_idx, s in enumerate(steps):
        obs = s[0].get('observation') or {}
        px = (obs.get('market') or {}).get('prices') or {}
        m_px = float(px.get('MILK', 160) or 160)
        w_px = float(px.get('WHEAT', 25) or 25)
        
        milk_min = min(milk_min, m_px)
        wheat_max = max(wheat_max, w_px)
        
        if m_px <= 15.0 and w_px >= 30.0:
            triggers.append(s_idx)
            
    print(f"Ep {eid}: Min Milk={milk_min:.1f}, Max Wheat={wheat_max:.1f} | Anti-glut trigger count: {len(triggers)}")
