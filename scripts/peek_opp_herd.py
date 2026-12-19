import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (242, 243, 265, 266, 267):
    f = (obs(t, 1).get('farms', []) or [])[1]
    h = Counter()
    for row in f['tiles']:
        for c in row:
            if isinstance(c, dict) and 'animal' in c:
                h[c['animal']] += 1
    m = f.get("money")
    print(f's{t}: opp herd={dict(h)} money={m:,.0f}')
