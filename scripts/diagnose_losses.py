import json

path = 'rivals/replays/v62/episode-105945440-replay.json'
d = json.load(open(path, encoding='utf-8'))
steps = d['steps']

print(f"Total steps in replay: {len(steps)}")
last = steps[-1]
print("Final rewards:", last[0].get("reward"), last[1].get("reward"))
print("Final status:", last[0].get("status"), last[1].get("status"))

# Check errors on any step
for s, st in enumerate(steps):
    for p in (0, 1):
        if st[p].get("status") not in ("ACTIVE", "DONE", None):
            print(f"Step {s} player {p} status: {st[p].get('status')}")

# Check when Player 0 (v62) money diverged from normal
for s in (24, 48, 72, 96, 120, 144, 168, 192, 216, 240, 360, 480, 600, 718):
    obs = steps[s][0]['observation']
    f0 = obs['farms'][0]
    f1 = obs['farms'][1]
    m0 = f0.get('money')
    m1 = f1.get('money')
    mkt = obs.get('market', {}).get('prices', {})
    print(f"s{s:3d} (d{s//24:2d}): p0 money=${m0:<7,.0f} | p1 money=${m1:<7,.0f} | MILK={mkt.get('MILK')} WOOL={mkt.get('WOOL')}")
