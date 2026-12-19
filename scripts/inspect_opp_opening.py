import json

for eid in [106388441, 106195206, 106187874, 106486666]:
    data = json.load(open(f'rivals/replays/v63/episode-{eid}-replay.json', encoding='utf-8'))
    steps = data.get('steps', [])
    # Find opponent seat
    r0 = steps[-1][0].get('reward', 0)
    r1 = steps[-1][1].get('reward', 0)
    # v63 reward in 106388441 was $59,769 (seat 0)
    # let's find which seat has the bigger reward (since these are losses, opponent is the winner)
    opp_seat = 1 if r1 > r0 else 0
    print(f"\n=== Replay {eid} (Winner Seat {opp_seat}, Reward ${max(r0, r1):,.0f}) ===")
    for s in range(12):
        act = steps[s][opp_seat].get('action') or {}
        print(f"Step {s:2d}: market={act.get('market')} | farmer={act.get('farmer')} | hands={act.get('hands')}")
