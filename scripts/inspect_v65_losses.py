import os, json

replays_dir = "rivals/replays/v65"
loss_eids = [106775289, 106776619, 106779039, 106782076, 106783952, 106785857]

for eid in loss_eids:
    p = os.path.join(replays_dir, f"episode-{eid}-replay.json")
    if not os.path.exists(p):
        continue
    with open(p, "r") as f:
        data = json.load(f)
    steps = data["steps"]
    
    # Determine who is v65
    # Look at step 0
    agents = data.get("agents", [])
    # Or find from submission id in agents
    last_step = steps[-1]
    last_obs = last_step[0]["observation"]
    
    # Check seat of v65:
    # 106779039 is seat 0, others are seat 1
    v_seat = 0 if eid == 106779039 else 1
    opp_seat = 1 - v_seat
    
    v_farm = last_obs["farms"][v_seat]
    opp_farm = last_obs["farms"][opp_seat]
    
    # Count animals / structures on tiles
    def inspect_tiles(tiles):
        counts = {}
        for row in tiles:
            for t in row:
                if not t or not isinstance(t, dict):
                    continue
                anim = t.get("animal")
                if anim:
                    counts[anim] = counts.get(anim, 0) + 1
                crop = t.get("crop")
                if crop:
                    counts[crop] = counts.get(crop, 0) + 1
        return counts

    v_tiles = inspect_tiles(v_farm["tiles"])
    opp_tiles = inspect_tiles(opp_farm["tiles"])
    
    mkt = last_obs.get("market", {})
    prices = mkt.get("prices", {})
    milk_p = prices.get("MILK", 0)
    wool_p = prices.get("WOOL", 0)
    wheat_p = prices.get("WHEAT", 0)
    
    v_money = v_farm["money"]
    opp_money = opp_farm["money"]
    diff = v_money - opp_money
    
    print(f"==================================================")
    print(f"Ep {eid} | v65 (Seat {v_seat}): ${v_money:,.0f} vs Opp (Seat {opp_seat}): ${opp_money:,.0f} | Margin: {diff:+,.0f}")
    print(f"  v65 Tiles: {v_tiles}")
    print(f"  Opp Tiles: {opp_tiles}")
    print(f"  End Market: MILK=${milk_p:.1f}, WOOL=${wool_p:.1f}, WHEAT=${wheat_p:.1f}")
