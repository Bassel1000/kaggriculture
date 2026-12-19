import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (28, 29, 30, 39, 41):
    for pi, tag in ((0, 'us'), (1, 'opp')):
        f = (obs(t, pi).get('farms', []) or [])[pi]
        farmer = f.get("farmer")
        hands = f.get("hands")
        print(f's{t} {tag}: farmer={farmer} hands={hands}')
