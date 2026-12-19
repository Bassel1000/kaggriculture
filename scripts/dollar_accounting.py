import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data['steps']

s0_dollars = {}
s1_dollars = {}

for s in range(1, len(steps)):
    f0_prev = steps[s-1][0]['observation']['farms'][0]['money']
    f0_curr = steps[s][0]['observation']['farms'][0]['money']
    f1_prev = steps[s-1][0]['observation']['farms'][1]['money']
    f1_curr = steps[s][0]['observation']['farms'][1]['money']
    
    # Check what was sold
    a0 = steps[s-1][0].get('action', {}).get('market', [])
    a1 = steps[s-1][1].get('action', {}).get('market', [])
    
    sells0 = [o for o in a0 if isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == 'SELL']
    sells1 = [o for o in a1 if isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == 'SELL']
    
    # If only one item sold, we know exact dollars:
    if len(sells0) == 1 and f0_curr > f0_prev:
        it = sells0[0][1]
        s0_dollars[it] = s0_dollars.get(it, 0) + (f0_curr - f0_prev)
    if len(sells1) == 1 and f1_curr > f1_prev:
        it = sells1[0][1]
        s1_dollars[it] = s1_dollars.get(it, 0) + (f1_curr - f1_prev)

print("Ep 106195206 Approximate Dollars Earned (Single-item sell turns):")
print("Seat 0:", {k: f"${v:,.0f}" for k, v in s0_dollars.items()})
print("Seat 1:", {k: f"${v:,.0f}" for k, v in s1_dollars.items()})
