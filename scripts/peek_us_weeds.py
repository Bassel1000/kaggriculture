import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (188, 189, 190, 191, 192, 193, 215, 216):
    f = (obs(t, 0).get('farms', []) or [])[0]
    weeds = [(x, y) for y, row in enumerate(f['tiles']) for x, c in enumerate(row)
             if isinstance(c, dict) and c.get('kind') == 'WEED']
    farmer = f.get("farmer")
    hands = f.get("hands")
    print(f's{t}: weeds={weeds} farmer={farmer} hands={hands}')
