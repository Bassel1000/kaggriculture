import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (190, 192, 194, 196, 198, 200, 205, 210, 215, 216):
    o = obs(t, 0)
    f = (o.get('farms', []) or [])[0]
    h = Counter()
    for row in f['tiles']:
        for c in row:
            if isinstance(c, dict) and 'animal' in c:
                h[c['animal']] += 1
    shed = (o.get('private', {}) or {}).get('shed', {})
    m = f.get("money")
    print(f's{t}: herd={dict(h)} shed={shed} money={m:,.0f}')
