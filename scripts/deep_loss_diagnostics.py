import os
import json
import glob

replays_dir = "rivals/replays/v65"
replay_files = glob.glob(os.path.join(replays_dir, "episode-*-replay.json"))

print(f"Analyzing {len(replay_files)} downloaded replays in {replays_dir}...\n")

v65_sub = 56097167

for p in sorted(replay_files):
    eid = os.path.basename(p).split("-")[1]
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    steps = data.get("steps", [])
    if not steps:
        continue
    
    # Identify v65 seat from info TeamNames
    info = data.get("info", {})
    team_names = info.get("TeamNames", [])
    v_seat = None
    opp_name = "Opponent"
    for i, name in enumerate(team_names):
        if "Bassel" in (name or "") or "Elbahnasy" in (name or ""):
            v_seat = i
        else:
            opp_name = name
            
    if v_seat is None:
        # fallback to checking reward matching sub_56097167 if needed
        continue
        
    opp_seat = 1 - v_seat
    last_step = steps[-1]
    last_obs = last_step[0]["observation"]
    
    v_farm = last_obs["farms"][v_seat]
    opp_farm = last_obs["farms"][opp_seat]
    
    def get_summary(farm):
        counts = {}
        for row in farm.get("tiles", []):
            for t in row:
                if not t or not isinstance(t, dict):
                    continue
                anim = t.get("animal")
                if anim:
                    counts[anim] = counts.get(anim, 0) + 1
                crop = t.get("crop")
                if crop:
                    counts[crop] = counts.get(crop, 0) + 1
        return counts, len(farm.get("workers", []))

    v_counts, v_workers = get_summary(v_farm)
    opp_counts, opp_workers = get_summary(opp_farm)
    
    mkt = last_obs.get("market", {})
    prices = mkt.get("prices", {})
    milk_p = prices.get("MILK", 0)
    wool_p = prices.get("WOOL", 0)
    wheat_p = prices.get("WHEAT", 0)
    
    v_money = v_farm["money"]
    opp_money = opp_farm["money"]
    diff = v_money - opp_money
    
    res = "WIN" if diff > 0 else "LOSS"
    
    print(f"=== Ep {eid} | {res} (Margin: {diff:+,.0f}) ===")
    print(f"  v65 (Seat {v_seat}): ${v_money:,.0f} | Workers: {v_workers} | Assets: {v_counts}")
    print(f"  Opp {opp_name} (Seat {opp_seat}): ${opp_money:,.0f} | Workers: {opp_workers} | Assets: {opp_counts}")
    print(f"  Market: MILK=${milk_p:.1f}, WOOL=${wool_p:.1f}, WHEAT=${wheat_p:.1f}\n")
