import json

r = json.load(open('rivals/replays/v73/episode-108711579-replay.json'))
steps = r['steps']
d = json.load(open('actions.json'))

print("--- US seat ops s216-232 ---")
for t in range(216, 232):
    a = steps[t][0].get('action', {})
    if isinstance(a, str):
        a = json.loads(a)
    o = steps[t][0].get('observation', {})
    if isinstance(o, str):
        o = json.loads(o)
    f = (o.get('farms', []) or [])[0]
    m = f.get('money')
    print(f's{t}: money={m:,.0f} act={a.get("market")}')

print("\n--- US seat ops s217-218 area, plan expectation ---")
for t in range(216, 232):
    print(f"plan0[{t-1}]:", d[0][t-1].get('market'))
