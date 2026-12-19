"""Forensic analysis of v77 losses."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
replays_dir = ROOT / 'rivals/replays/v77'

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

def analyze_replay(file_path):
    data = json.loads(file_path.read_text())
    steps = data['steps']
    info = data.get('info', {})
    teams = info.get('TeamNames', ['P0', 'P1'])
    
    # Identify our seat
    # SUB = 56392634
    us = None
    opp = None
    agents = info.get('Agents', [])
    for idx, a in enumerate(agents):
        if a.get('SubmissionId') == 56392634:
            us = idx
        else:
            opp = idx
    if us is None:
        # fallback: check team names or assumption
        us = 0
        opp = 1

    final_0 = steps[-1][0]['reward']
    final_1 = steps[-1][1]['reward']
    our_reward = steps[-1][us]['reward']
    opp_reward = steps[-1][opp]['reward']
    margin = our_reward - opp_reward

    print(f"\n=======================================================")
    print(f"REPLAY: {file_path.name}")
    print(f"Match: Seat {us} Us ({our_reward:,}) vs Seat {opp} {teams[opp]} ({opp_reward:,}) | Margin: {margin:+,}")

    # Track herd, crops, cash, and shed at key checkpoints
    checkpoints = [24, 48, 96, 144, 240, 360, 480, 600, 696, 719]
    print(f"\n{'Turn':<6} | {'Us Cash':<9} {'Opp Cash':<9} | {'Us Herd':<14} {'Opp Herd':<14} | {'Wool Px':<7} {'Milk Px':<7} {'Straw Px':<8}")
    print("-" * 85)

    v77_dump_events = []

    for t_idx, step in enumerate(steps):
        t = t_idx - 1  # Kaggle replay step 0 is initial state, step 1 is turn 0 action
        o_us = obj(step[us]['observation'])
        o_opp = obj(step[opp]['observation'])
        f_us = (o_us.get('farms') or [{}])[us] if 'farms' in o_us else {}
        f_opp = (o_opp.get('farms') or [{}])[opp] if 'farms' in o_opp else {}

        # Check for market actions by Us
        act_us = obj(step[us]['action'])
        mkt_us = act_us.get('market') or []
        for order in mkt_us:
            if len(order) >= 3 and order[0] == 'SELL' and order[1] in ('WOOL', 'STRAWBERRY'):
                # Was this from _v77_wool_dump? (exec_turn >= 240, shed >= 55, etc.)
                v77_dump_events.append((t, order[1], order[2], o_us.get('market', {}).get('prices', {}).get(order[1])))

        if t in checkpoints or t == 719:
            px = o_us.get('market', {}).get('prices', {})
            wool_px = px.get('WOOL', 0)
            milk_px = px.get('MILK', 0)
            straw_px = px.get('STRAWBERRY', 0)

            herd_us = f"{census(f_us).get('COW',0)}C/{census(f_us).get('SHEEP',0)}S/{census(f_us).get('GOOSE',0)}G"
            herd_opp = f"{census(f_opp).get('COW',0)}C/{census(f_opp).get('SHEEP',0)}S/{census(f_opp).get('GOOSE',0)}G"

            print(f"{t:<6} | ${f_us.get('money',0):<8} ${f_opp.get('money',0):<8} | {herd_us:<14} {herd_opp:<14} | ${wool_px:<6.1f} ${milk_px:<6.1f} ${straw_px:<7.1f}")

    print(f"\nTotal WOOL/STRAWBERRY SELL events by Us: {len(v77_dump_events)}")
    for ev in v77_dump_events[:10]:
        print(f"  t={ev[0]}: SOLD {ev[2]} {ev[1]} at px ${ev[3]}")
    if len(v77_dump_events) > 10:
        print(f"  ... and {len(v77_dump_events) - 10} more.")

    # End game crops and shed
    f_us_end = (obj(steps[-1][us]['observation']).get('farms') or [{}])[us]
    f_opp_end = (obj(steps[-1][opp]['observation']).get('farms') or [{}])[opp]
    print(f"\nFinal Us Crops: {crops(f_us_end)} | Opp Crops: {crops(f_opp_end)}")
    shed_us = obj(steps[-1][us]['observation']).get('private', {}).get('shed', {})
    shed_opp = obj(steps[-1][opp]['observation']).get('private', {}).get('shed', {})
    print(f"Final Us Shed: {shed_us}")
    print(f"Final Opp Shed: {shed_opp}")

if __name__ == '__main__':
    for p in sorted(replays_dir.glob('*.json')):
        analyze_replay(p)
