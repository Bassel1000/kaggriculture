import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in range(241, 248):
    a = steps[t][0].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    f = (obs(t, 0).get('farms', []) or [])[0]
    m = f.get("money")
    print(f's{t}: money={m:,.0f} act={a.get("market")}')

# goose price in town shops? check obs['town']
o = obs(242, 0)
print('town:', json.dumps(o.get('town', {}))[:600])
