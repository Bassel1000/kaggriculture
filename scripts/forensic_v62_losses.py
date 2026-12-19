import json
import os
import glob

sub_id = 56040528

files = sorted(glob.glob("rivals/replays/v62/episode-*-replay.json"))
print(f"Analyzing {len(files)} replays...")

for path in files:
    eid = os.path.basename(path).split("-")[1]
    data = json.load(open(path, encoding='utf-8'))
    steps = data.get("steps", [])
    if not steps:
        continue

    # Identify seats
    ep_info = data.get("info", {})
    # In replay steps: step 0 has observation with "players" or agents
    # Let's find v62 seat
    # Check submission IDs in agents if available or from sub_56040528.json
    # Or from step[-1] rewards
    last_step = steps[-1]
    r0 = last_step[0].get("reward", 0)
    r1 = last_step[1].get("reward", 0)
    
    # Let's find seat by matching rewards with sub_56040528.json or looking at agents
    # In Kaggle replays: data['specification'] or data['rewards'] or data['agents']
    # Let's inspect step 1 obs
    obs1 = steps[1][0].get("observation") or {}
    farms1 = obs1.get("farms", [{}, {}])
    
    # We can determine v62 seat from the episode list JSON
    # Let's load the episode JSON
    # If not loaded, we can match eid in sub_56040528.json
    v_seat = None
    with open("rivals/episodes/v62/sub_56040528.json", "r", encoding="utf-8") as f:
        all_eps = json.load(f)
    for e in all_eps:
        ep_obj = e.get("episode") or e
        if str(ep_obj.get("id")) == str(eid):
            for i, a in enumerate(ep_obj.get("agents") or []):
                if a.get("submissionId") == sub_id:
                    v_seat = i
            break
            
    if v_seat is None:
        # Fallback: check which reward matches
        print(f"Could not find seat for eid {eid}")
        continue
        
    opp_seat = 1 - v_seat
    v_rew = steps[-1][v_seat].get("reward") or 0
    opp_rew = steps[-1][opp_seat].get("reward") or 0
    diff = v_rew - opp_rew
    
    print(f"\n=======================================================")
    print(f"Episode {eid}: Seat {v_seat} (v62: ${v_rew:,.0f}) vs Seat {opp_seat} (Opp: ${opp_rew:,.0f}) | Diff: {diff:+,.0f}")
    print(f"=======================================================")
    
    # Track inventory, animal count, money progression, weed, and market
    # Sample every day (step % 24 == 0)
    print(f"{'Step/Day':<10} | {'v62 Money':<10} | {'Opp Money':<10} | {'v62 Cows':<8} | {'v62 Sheep':<9} | {'Opp Cows':<8} | {'Opp Sheep':<9} | {'v62 Weeds':<9}")
    print("-" * 88)
    
    # Total accounting
    sales = [{ }, { }]
    buys = [{ }, { }]
    hires_count = [0, 0]
    
    for s_idx, step_data in enumerate(steps):
        # Observation is in step_data[0]['observation']
        obs = step_data[0].get("observation") or {}
        farms = obs.get("farms") or [{}, {}]
        
        # Check day marker
        if s_idx in (24, 72, 120, 240, 360, 480, 600, 696, 719):
            day = s_idx // 24
            m0 = farms[v_seat].get("money", 0)
            m1 = farms[opp_seat].get("money", 0)
            
            # Count animals & weeds
            v_tiles = farms[v_seat].get("tiles") or []
            opp_tiles = farms[opp_seat].get("tiles") or []
            
            v_cows = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
            v_sheep = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
            v_weeds = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("crop") == "WEED")
            
            opp_cows = sum(1 for row in opp_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
            opp_sheep = sum(1 for row in opp_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
            
            print(f"D{day:<2} (s{s_idx:<3}) | ${m0:<9,.0f} | ${m1:<9,.0f} | {v_cows:<8} | {v_sheep:<9} | {opp_cows:<8} | {opp_sheep:<9} | {v_weeds:<9}")

        # Accumulate market ops
        for p in (0, 1):
            act = step_data[p].get("action") or {}
            mkt = act.get("market") or []
            for order in mkt:
                if not order:
                    continue
                cmd = order[0]
                if cmd == "HIRE":
                    hires_count[p] += 1
                elif len(order) >= 3:
                    item, qty = order[1], order[2]
                    if cmd == "SELL":
                        sales[p][item] = sales[p].get(item, 0) + qty
                    elif cmd in ("BUY_PRODUCT", "BUY_SEED", "BUY_ANIMAL"):
                        buys[p][item] = buys[p].get(item, 0) + qty

    print("\n--- Cumulative Sales ---")
    all_items = sorted(set(list(sales[0].keys()) + list(sales[1].keys())))
    print(f"{'Item':<12} | {'v62 Sold':<10} | {'Opp Sold':<10}")
    for it in all_items:
        print(f"{it:<12} | {sales[v_seat].get(it, 0):<10} | {sales[opp_seat].get(it, 0):<10}")

    print("\n--- Cumulative Buys & Hires ---")
    buy_items = sorted(set(list(buys[0].keys()) + list(buys[1].keys())))
    for it in buy_items:
        print(f"{it:<12} | {buys[v_seat].get(it, 0):<10} | {buys[opp_seat].get(it, 0):<10}")
    print(f"{'HIRES':<12} | {hires_count[v_seat]:<10} | {hires_count[opp_seat]:<10}")
