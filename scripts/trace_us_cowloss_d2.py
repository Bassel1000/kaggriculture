import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


prev = None
for t in range(24, 50):
    f = (obs(t, 0).get('farms', []) or [])[0]
    cows = {}
    for y, row in enumerate(f['tiles']):
        for x, c in enumerate(row):
            if isinstance(c, dict) and c.get('animal') == 'COW':
                cows[(x, y)] = c.get('consecutive_unfed')
    if cows != prev:
        print(f's{t}: us cows={cows}')
        prev = cows

print()
for t in range(24, 50):
    a = steps[t][0].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    for o in (a.get('market') or []):
        if o and 'COW' in str(o):
            print(f's{t}: cow op {o}')
    shed = (obs(t, 0).get('private', {}) or {}).get('shed', {})
    if shed.get('COW'):
        print(f's{t}: shed COW={shed["COW"]}')
