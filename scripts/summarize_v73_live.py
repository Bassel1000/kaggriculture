import json

eps = json.load(open('rivals/episodes/tmp/v73_56186966.json'))
sub_id = 56186966
parsed = []
for e in eps:
    ep = e.get('episode') or e
    ags = ep.get('agents') or []
    me = next((i for i, a in enumerate(ags) if a.get('submissionId') == sub_id), None)
    if me is None:
        continue
    opp = ags[1 - me]
    r = (ags[me].get('reward') or 0) - (opp.get('reward') or 0)
    parsed.append((ep.get('creationTime', {}).get('seconds', 0), r))
parsed.sort(key=lambda x: x[0])
n = len(parsed)
w = sum(1 for _, r in parsed if r > 0)
l = sum(1 for _, r in parsed if r < 0)
t = n - w - l
print(f'total {n}: {w}W-{t}T-{l}L')
for k in (10, 30, 60, 100, 150, 200):
    seg = parsed[-k:]
    sw = sum(1 for _, r in seg if r > 0)
    sl = sum(1 for _, r in seg if r < 0)
    st = k - sw - sl
    print(f'last {k}: {sw}W-{st}T-{sl}L')
big = [(e, r) for e, r in parsed if r < -20000]
print(f'blowout losses (< -20k): {len(big)}')
print('blowout USD: {:+,}'.format(sum(r for _, r in big)))
close = [(e, r) for e, r in parsed if -3000 <= r <= 0]
print('close losses (-3k..0): {}, total {:+,}'.format(len(close), sum(r for _, r in close)))
