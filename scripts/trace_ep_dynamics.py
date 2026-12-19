import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data['steps']

for s in [24, 48, 72, 96, 120, 144, 168, 192, 216, 240, 288, 336, 384, 432, 480, 528, 576, 624, 672, 719]:
    f0 = steps[s][0]['observation']['farms'][0]
    f1 = steps[s][0]['observation']['farms'][1]
    m0, m1 = f0['money'], f1['money']
    c0 = sum(1 for r in f0['tiles'] for t in r if isinstance(t, dict) and t.get('animal') == 'COW')
    s0 = sum(1 for r in f0['tiles'] for t in r if isinstance(t, dict) and t.get('animal') == 'SHEEP')
    c1 = sum(1 for r in f1['tiles'] for t in r if isinstance(t, dict) and t.get('animal') == 'COW')
    s1 = sum(1 for r in f1['tiles'] for t in r if isinstance(t, dict) and t.get('animal') == 'SHEEP')
    h0 = len(f0.get('hands', []))
    h1 = len(f1.get('hands', []))
    print(f"Step {s:3d} (Day {s//24:2d}) | Opp (Seat 0): ${m0:7,.0f} (C{c0} S{s0} H{h0}) | v63 (Seat 1): ${m1:7,.0f} (C{c1} S{s1} H{h1}) | Diff: ${m1-m0:+7,.0f}")
