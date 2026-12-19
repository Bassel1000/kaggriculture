import json
from collections import Counter

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in range(241, 244):
    a = steps[t][1].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    f = (obs(t, 1).get('farms', []) or [])[1]
    m = f.get("money")
    print(f's{t} opp: money={m:,.0f} act={a.get("market")}')

for t in range(265, 268):
    a = steps[t][1].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    f = (obs(t, 1).get('farms', []) or [])[1]
    m = f.get("money")
    print(f's{t} opp: money={m:,.0f} act={a.get("market")}')
