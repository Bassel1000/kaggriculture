import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data['steps']

print(f"{'Step':<5} | {'Item':<11} | {'Price':<7} | {'S0 Sells':<12} | {'S1 Sells':<12}")
print("-" * 55)

for s in range(len(steps)):
    obs = steps[s][0]['observation']
    px = obs.get('market', {}).get('prices', {})
    
    a0 = steps[s][0].get('action', {}).get('market', [])
    a1 = steps[s][1].get('action', {}).get('market', [])
    
    s0_items = [(o[1], o[2]) for o in a0 if isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == 'SELL' and o[1] in ('WOOL', 'MELON', 'STRAWBERRY')]
    s1_items = [(o[1], o[2]) for o in a1 if isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == 'SELL' and o[1] in ('WOOL', 'MELON', 'STRAWBERRY')]
    
    if s0_items or s1_items:
        items = set([x[0] for x in s0_items] + [x[0] for x in s1_items])
        for it in items:
            s0_q = sum(x[1] for x in s0_items if x[0] == it)
            s1_q = sum(x[1] for x in s1_items if x[0] == it)
            p = px.get(it, 0)
            print(f"{s:<5} | {it:<11} | ${p:<6.1f} | {s0_q:<12} | {s1_q:<12}")
