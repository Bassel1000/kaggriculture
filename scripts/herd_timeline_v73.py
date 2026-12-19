import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for day in (8, 9, 10, 11, 12, 16, 20, 29):
    t = min(day * 24, len(steps) - 1)
    for pi, tag in ((0, 'US'), (1, 'OPP')):
        f = (obs(t, pi).get('farms', []) or [])[pi]
        h = Counter()
        for row in f['tiles']:
            for c in row:
                if isinstance(c, dict) and 'animal' in c:
                    h[c['animal']] += 1
        print(f'd{day} [{tag}] herd={dict(h)} money={f.get("money"):,.0f}')
