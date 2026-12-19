import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data.get('steps', [])

print(f"{'Step':<5} | {'v63 Shed Wheat':<15} | {'v63 Shed Milk':<15} | {'v63 Milk Px':<12} | {'v63 Act':<35}")
print("-" * 90)

for s in range(250, 450, 10):
    obs0 = steps[s][0].get('observation') or {}
    # in 106195206, v63 was seat 1
    farms = obs0.get('farms') or [{}, {}]
    f1 = farms[1]
    
    # We can check private shed if available or inventory
    px = (obs0.get('market') or {}).get('prices') or {}
    m_px = float(px.get('MILK', 0))
    
    a1 = str((steps[s][1].get('action') or {}).get('market') or '')[:33]
    print(f"{s:<5} | Farm1 Money: ${f1.get('money', 0):<8,.0f} | Milk Px: ${m_px:<7.1f} | S1 Mkt: {a1}")
