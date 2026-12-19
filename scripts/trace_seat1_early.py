import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data.get('steps', [])

print(f"{'Step':<5} | {'S0 Money':<9} | {'S1 Money':<9} | {'Wheat Px':<9} | {'Sheep Px':<9} | {'S0 Act':<40} | {'S1 Act':<40}")
print("-" * 125)

for s in range(40):
    obs = steps[s][0].get('observation') or {}
    px = (obs.get('market') or {}).get('prices') or {}
    farms = obs.get('farms') or [{}, {}]
    m0 = farms[0].get('money', 0)
    m1 = farms[1].get('money', 0)
    
    a0 = steps[s][0].get('action') or {}
    a1 = steps[s][1].get('action') or {}
    
    mkt0 = str(a0.get('market') or '')[:38]
    mkt1 = str(a1.get('market') or '')[:38]
    
    w_px = px.get('WHEAT', 0)
    s_px = px.get('SHEEP', 0)
    
    print(f"{s:<5} | ${m0:<8,.1f} | ${m1:<8,.1f} | {w_px:<9.1f} | {s_px:<9.1f} | {mkt0:<40} | {mkt1:<40}")
