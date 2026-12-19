import json
import glob

files = sorted(glob.glob('rivals/replays/v63/episode-*-replay.json'))
print(f"Checking {len(files)} replays for trapped wool...")

for path in files:
    eid = path.split('-')[1]
    data = json.load(open(path, encoding='utf-8'))
    steps = data.get('steps', [])
    
    # Check v63 seat
    r0 = steps[-1][0].get('reward', 0)
    r1 = steps[-1][1].get('reward', 0)
    # v63 was seat 0 or seat 1
    # let's check both seats shed wool at step 500 and 700
    for seat in (0, 1):
        priv500 = steps[500][seat].get('observation', {}).get('private', {}).get('shed', {})
        priv700 = steps[700][seat].get('observation', {}).get('private', {}).get('shed', {})
        w500 = priv500.get('WOOL', 0)
        w700 = priv700.get('WOOL', 0)
        m500 = priv500.get('MILK', 0)
        m700 = priv700.get('MILK', 0)
        if w500 > 0 or w700 > 0:
            print(f"Ep {eid} Seat {seat}: Step 500 Wool={w500}, Milk={m500} | Step 700 Wool={w700}, Milk={m700}")
