import json
from pathlib import Path

data = json.loads(Path('rivals/replays/v77/episode-111273237-replay.json').read_text())
steps = data['steps']
info = data['info']
print('info:', info)
s0 = steps[-1][0]['reward']
s1 = steps[-1][1]['reward']
print(f'Final rewards: Seat 0 = {s0:,} | Seat 1 = {s1:,}')

# Who is who?
agents = info.get('Agents', [])
for i, a in enumerate(agents):
    print(f"Seat {i}: SubId={a.get('SubmissionId')} Reward={steps[-1][i]['reward']}")

sales0 = []
sales1 = []

for t in range(1, len(steps)):
    act0 = json.loads(steps[t][0]['action']) if isinstance(steps[t][0]['action'], str) else steps[t][0]['action']
    act1 = json.loads(steps[t][1]['action']) if isinstance(steps[t][1]['action'], str) else steps[t][1]['action']
    mkt0 = act0.get('market', [])
    mkt1 = act1.get('market', [])
    for o in mkt0:
        if len(o) >= 3 and o[0] == 'SELL':
            sales0.append((t, o[1], o[2]))
    for o in mkt1:
        if len(o) >= 3 and o[0] == 'SELL':
            sales1.append((t, o[1], o[2]))

print(f"\nSeat 0 sales count: {len(sales0)} | Seat 1 sales count: {len(sales1)}")

# Sum quantities sold per item
from collections import defaultdict
tot0 = defaultdict(int)
tot1 = defaultdict(int)
for _, item, q in sales0: tot0[item] += q
for _, item, q in sales1: tot1[item] += q
print("Seat 0 total items sold:", dict(tot0))
print("Seat 1 total items sold:", dict(tot1))

# Check revenue differences turn by turn
for t in range(240, 720, 48):
    o0 = json.loads(steps[t][0]['observation']) if isinstance(steps[t][0]['observation'], str) else steps[t][0]['observation']
    o1 = json.loads(steps[t][1]['observation']) if isinstance(steps[t][1]['observation'], str) else steps[t][1]['observation']
    m0 = o0['farms'][0]['money']
    m1 = o1['farms'][1]['money']
    shed0 = o0.get('private', {}).get('shed', {})
    shed1 = o1.get('private', {}).get('shed', {})
    px = o0.get('market', {}).get('prices', {})
    print(f"t={t:3d}: S0 ${m0:10,.0f} (shed wool: {shed0.get('WOOL',0):2d}) | S1 ${m1:10,.0f} (shed wool: {shed1.get('WOOL',0):2d}) | Wool: ${px.get('WOOL',0):3.0f}, Milk: ${px.get('MILK',0):3.0f}")
