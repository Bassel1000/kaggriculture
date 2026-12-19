import json

def trace_strawberries(eid):
    rep = json.load(open(f"rivals/replays/v55/episode-{eid}-replay.json"))
    steps = rep["steps"]
    
    # Check sub_55961991.json to find v55 seat
    with open("rivals/episodes/v55/sub_55961991.json") as f:
        all_eps = json.load(f)
    seat = 0
    for e in all_eps:
        ep_obj = e.get("episode") or e
        if ep_obj.get("id") == eid:
            for i, a in enumerate(ep_obj.get("agents", [])):
                if a.get("submissionId") == 55961991:
                    seat = i
    opp_seat = 1 - seat
    
    print(f"\nTracing Strawberries for Ep {eid} (v55 is Seat {seat}, Opp is Seat {opp_seat}):")
    # Count plants, waters, harvests for both seats
    plants = [0, 0]
    waters = [0, 0]
    harvests = [0, 0]
    weeds_encountered = [0, 0]
    
    for st, s in enumerate(steps):
        for p in (0, 1):
            act = s[p].get("action", {}) or {}
            all_ops = [act.get("farmer", ["PASS"])] + (act.get("hands", []) or [])
            for op in all_ops:
                if not isinstance(op, list) or not op: continue
                if op[0] == "PLANT" and len(op) > 1 and op[1] == "STRAWBERRY":
                    plants[p] += 1
                elif op[0] == "WATER":
                    waters[p] += 1
                elif op[0] == "HARVEST":
                    harvests[p] += 1
                    
        # Check tile states at step 719
        if st == len(steps) - 1:
            for p in (0, 1):
                farm = s[p]["observation"]["farms"][p]
                straw_tiles = 0
                weed_tiles = 0
                for row in farm.get("tiles", []):
                    for t in row:
                        if isinstance(t, dict):
                            if t.get("crop") == "STRAWBERRY": straw_tiles += 1
                            if t.get("kind") == "WEED": weed_tiles += 1
                print(f"P{p} (v55={p==seat}): plants={plants[p]}, harvests={harvests[p]}, waters={waters[p]} | Final straw tiles={straw_tiles}, weeds={weed_tiles}")

trace_strawberries(104848679)
trace_strawberries(104856381)
trace_strawberries(104844391)
trace_strawberries(104869991)
