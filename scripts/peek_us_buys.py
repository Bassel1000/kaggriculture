import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']

for t in list(range(64, 70)) + list(range(87, 92)) + list(range(149, 156)):
    a = steps[t][0].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    o = steps[t][0].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    f = (o.get('farms', []) or [])[0]
    m = f.get("money")
    act = a.get("market")
    print(f's{t}: money={m:,.0f} act={act}')
