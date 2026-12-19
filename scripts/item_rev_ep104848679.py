import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data['steps']

s0_rev = {}
s1_rev = {}

for s in range(len(steps)):
    # Observe transactions from step changes in money or market actions
    # In Kaggle environment, we can compute revenue from actual executed sells:
    # Check private shed or money delta
    obs_prev = steps[s-1][0]['observation'] if s > 0 else None
    obs_curr = steps[s][0]['observation']
    if obs_prev:
        px = obs_prev.get('market', {}).get('prices', {})
        for p in (0, 1):
            act = steps[s-1][p].get('action', {})
            mkt = act.get('market', [])
            for o in mkt:
                if isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == 'SELL':
                    it = o[1]
                    qty = o[2] if len(o) >= 3 else 1
                    target = s0_rev if p == 0 else s1_rev
                    target[it] = target.get(it, 0) + qty

print("Ep 106195206 Units Sold:")
print("Seat 0 (Winner $88.5k):", s0_rev)
print("Seat 1 (v63 $54.1k):", s1_rev)
