import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (225, 227, 228, 229, 240, 241, 242, 265, 266):
    f = (obs(t, 0).get('farms', []) or [])[0]
    h = Counter()
    for row in f['tiles']:
        for c in row:
            if isinstance(c, dict) and 'animal' in c:
                h[c['animal']] += 1
    m = f.get("money")
    print(f's{t}: herd={dict(h)} money={m:,.0f}')
