import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


prev = None
for t in range(192, 217):
    f = (obs(t, 0).get('farms', []) or [])[0]
    cows = {}
    for y, row in enumerate(f['tiles']):
        for x, c in enumerate(row):
            if isinstance(c, dict) and c.get('animal') == 'COW':
                cows[(x, y)] = c.get('consecutive_unfed')
    if cows != prev:
        print(f's{t}: cows={cows}')
    prev = cows
