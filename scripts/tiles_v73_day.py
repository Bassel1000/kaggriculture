import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for day in (6, 7, 8, 9):
    t = day * 24
    for pi, tag in ((0, 'US'), (1, 'OPP')):
        f = (obs(t, pi).get('farms', []) or [])[pi]
        h = Counter()
        kinds = Counter()
        for row in f['tiles']:
            for c in row:
                if isinstance(c, dict):
                    if 'animal' in c:
                        h[c['animal']] += 1
                    kinds[c.get('kind', 'EMPTY')] += 1
        quads = f.get('unlocked_quadrants')
        print(f'd{day} [{tag}]: {dict(h)} kinds={dict(kinds)} quads={quads} money={f.get("money"):,.0f}')
