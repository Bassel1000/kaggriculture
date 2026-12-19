"""Trace day-1 cash flow both seats from the replay: every money change + op."""
import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']


def obs(t, pi):
    o = steps[t][pi].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    return o


def act(t, pi):
    a = steps[t][pi].get('action', {})
    if isinstance(a, str):
        try:
            a = json.loads(a)
        except Exception:
            a = {}
    return a


prev = {0: 3000, 1: 3000}
for t in range(0, 50):
    for pi in (0, 1):
        f = (obs(t, pi).get('farms', []) or [])[pi]
        m = f.get('money')
        a = act(t, pi).get('market') or []
        if m != prev[pi] or a:
            print(f's{t} p{pi}: money={m:,.0f} (was {prev[pi]:,}) act={a}')
        prev[pi] = m
