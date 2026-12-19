import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']
d = json.load(open('actions.json'))

for t in (26, 27, 46, 47, 48, 140, 141, 142):
    a = steps[t][0].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    p = d[0][t - 1]
    print(f's{t}:')
    print(f'  live: farmer={a.get("farmer")} hands={a.get("hands")}')
    print(f'  plan: farmer={p.get("farmer")} hands={p.get("hands")}')
