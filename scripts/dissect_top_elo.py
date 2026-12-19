"""Dissect 3100+ Elo replays to find the top meta strategy."""
import json
from pathlib import Path
from collections import Counter, defaultdict

dest = Path('rivals/replays/top_elo')

def census(farm):
    if not farm or 'tiles' not in farm: return {}
    return dict(Counter(t['animal'] for row in farm['tiles'] for t in row
                        if isinstance(t, dict) and 'animal' in t))

def crops(farm):
    if not farm or 'tiles' not in farm: return {}
    return dict(Counter(t['crop'] for row in farm['tiles'] for t in row
                        if isinstance(t, dict) and 'crop' in t))

def obj(val):
    return json.loads(val) if isinstance(val, str) else val or {}

def analyze(p):
    data = json.loads(p.read_text())
    steps = data['steps']
    info = data.get('info', {})
    teams = info.get('TeamNames', ['P0', 'P1'])
    agents = info.get('Agents', [])

    print(f"\n{'='*75}")
    print(f"REPLAY: {p.name}")
    print(f"P0: {teams[0]} (Sub {agents[0].get('SubmissionId')}) -> Final ${steps[-1][0]['reward']:,}")
    print(f"P1: {teams[1]} (Sub {agents[1].get('SubmissionId')}) -> Final ${steps[-1][1]['reward']:,}")

    # Check opening 3 steps
    print("\n--- STEP 0 ACTIONS ---")
    for seat in (0, 1):
        act = obj(steps[1][seat]['action'])
        print(f"Seat {seat} ({teams[seat]}): Market: {act.get('market')}")

    # Track checkpoints
    print(f"\n{'Turn':<5} | {'P0 $':<8} {'P0 Herd':<14} {'P0 Hires':<8} | {'P1 $':<8} {'P1 Herd':<14} {'P1 Hires':<8} | {'Wool':<5} {'Milk':<5} {'Straw':<5}")
    print("-" * 80)
    for t in [24, 48, 96, 144, 240, 360, 480, 600, 696, 719]:
        step = steps[t]
        o0 = obj(step[0]['observation'])
        o1 = obj(step[1]['observation'])
        f0 = o0['farms'][0]
        f1 = o1['farms'][1]
        px = o0.get('market', {}).get('prices', {})
        h0 = f"{census(f0).get('COW',0)}C/{census(f0).get('SHEEP',0)}S/{census(f0).get('GOOSE',0)}G"
        h1 = f"{census(f1).get('COW',0)}C/{census(f1).get('SHEEP',0)}S/{census(f1).get('GOOSE',0)}G"
        n_hands0 = len(f0.get('hands', []))
        n_hands1 = len(f1.get('hands', []))
        print(f"{t:<5} | ${f0['money']:<7,.0f} {h0:<14} {n_hands0:<8} | ${f1['money']:<7,.0f} {h1:<14} {n_hands1:<8} | ${px.get('WOOL',0):<4.0f} ${px.get('MILK',0):<4.0f} ${px.get('STRAWBERRY',0):<4.0f}")

    # Final crops and items sold
    sales0 = defaultdict(int)
    sales1 = defaultdict(int)
    for t in range(1, len(steps)):
        for seat, sdict in ((0, sales0), (1, sales1)):
            act = obj(steps[t][seat]['action'])
            for o in act.get('market', []):
                if len(o) >= 3 and o[0] == 'SELL':
                    sdict[o[1]] += o[2]

    f0_end = obj(steps[-1][0]['observation'])['farms'][0]
    f1_end = obj(steps[-1][1]['observation'])['farms'][1]
    print(f"\nFinal P0 Crops: {crops(f0_end)} | P1 Crops: {crops(f1_end)}")
    print(f"Final P0 Unlocked Quadrants: {f0_end.get('unlocked_quadrants')}")
    print(f"Final P1 Unlocked Quadrants: {f1_end.get('unlocked_quadrants')}")
    print(f"P0 Total Sales: {dict(sales0)}")
    print(f"P1 Total Sales: {dict(sales1)}")

if __name__ == '__main__':
    for p in sorted(dest.glob('*.json')):
        analyze(p)
