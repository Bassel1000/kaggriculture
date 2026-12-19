import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in (198, 202, 207, 213, 215):
    f = (obs(t, 0).get('farms', []) or [])[0]
    farmer = f.get("farmer")
    hands = f.get("hands")
    print(f's{t}: farmer={farmer} hands={hands}')
