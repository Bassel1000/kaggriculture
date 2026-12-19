import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data.get('steps', [])

print(f"{'Step':<5} | {'S0 Money':<10} | {'S1 Money':<10} | {'S0 Act':<35} | {'S1 Act':<35}")
print("-" * 105)

for s in range(40, 160, 5):
    farms = (steps[s][0].get('observation') or {}).get('farms') or [{}, {}]
    m0 = farms[0].get('money', 0)
    m1 = farms[1].get('money', 0)
    
    a0 = str((steps[s][0].get('action') or {}).get('market') or '')[:33]
    a1 = str((steps[s][1].get('action') or {}).get('market') or '')[:33]
    
    print(f"{s:<5} | ${m0:<9,.1f} | ${m1:<9,.1f} | {a0:<35} | {a1:<35}")
