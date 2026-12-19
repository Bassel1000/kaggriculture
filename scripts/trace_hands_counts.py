import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


for t in range(0, 60):
    fu = (obs(t, 0).get('farms', []) or [])[0]
    fo = (obs(t, 1).get('farms', []) or [])[1]
    nu = len(fu.get('hands') or [])
    no = len(fo.get('hands') or [])
    if nu or no:
        print(f's{t}: us hands={nu} opp hands={no}')
