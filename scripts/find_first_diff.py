import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data.get('steps', [])

diffs = []
for s in range(len(steps)):
    a0 = steps[s][0].get('action') or {}
    a1 = steps[s][1].get('action') or {}
    # Compare market, farmer, hands
    m0 = a0.get('market')
    m1 = a1.get('market')
    f0 = a0.get('farmer')
    f1 = a1.get('farmer')
    h0 = a0.get('hands')
    h1 = a1.get('hands')
    
    if m0 != m1 or f0 != f1 or h0 != h1:
        diffs.append((s, f"m0={m0} vs m1={m1} | f0={f0} vs f1={f1} | h0={h0} vs h1={h1}"))

print(f"Total divergence steps: {len(diffs)}")
for s, desc in diffs[:20]:
    print(f"Step {s:3d}: {desc}")

print("\nLast 5 diffs:")
for s, desc in diffs[-5:]:
    print(f"Step {s:3d}: {desc}")
