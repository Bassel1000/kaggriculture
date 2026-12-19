import json
import os
import sys
import copy
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import kaggle_environments
import build.main_v62 as v62
from rivals.kernels import c95_main as c95
from scripts.tournament_benchmark import make_schedule_agent

dusta = make_schedule_agent("rivals/schedules/crop_dusta_s1_145k.json")
omni = make_schedule_agent("rivals/schedules/omni_sheep.json")

# Define v63 enhancement wrapper around v62
def v63_candidate(obs, configuration=None):
    # Get base v62 action
    act = v62.agent(obs, configuration)
    
    # Live market observations
    mkt = obs.get("market") or {}
    px = mkt.get("prices") or {}
    milk_px = float(px.get("MILK", 160) or 160)
    wheat_px = float(px.get("WHEAT", 25) or 25)
    wool_px = float(px.get("WOOL", 200) or 200)
    
    priv = obs.get("private") or {}
    shed = priv.get("shed") or {}
    
    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    
    # 1. Anti-glut wheat gate: if milk is collapsed (<= 15) and wheat is expensive, do not buy wheat
    suppress_wheat_feed = (milk_px <= 15.0 and wheat_px >= 25.0)
    
    mkt_orders = act.get("market") or []
    cleaned_mkt = []
    
    # Track existing sells
    sell_items = set()
    for o in mkt_orders:
        if not o:
            continue
        cmd = o[0]
        # Gate wheat buys if milk is dead
        if cmd == "BUY_PRODUCT" and len(o) >= 2 and o[1] == "WHEAT" and suppress_wheat_feed:
            continue
        # Filter phantom sells (selling an item we have 0 of in shed), except terminal steps
        if cmd == "SELL" and len(o) >= 2 and step < 712:
            it = o[1]
            have = max(0, int(shed.get(it, 0) or 0))
            if have <= 0:
                continue
            # Cap sell qty at what shed actually has
            if len(o) >= 3:
                o[2] = min(o[2], have)
            sell_items.add(it)
        cleaned_mkt.append(o)
        
    # 2. Wool monetization: if shed has surplus wool and price is good (>= 160), sell it!
    # Town center sells every 24 steps, shop sells every 4 steps
    wool_have = max(0, int(shed.get("WOOL", 0) or 0))
    if wool_have >= 2 and wool_px >= 160 and "WOOL" not in sell_items and len(cleaned_mkt) < 10 and step < 712:
        cleaned_mkt.append(["SELL", "WOOL", wool_have])
        
    act["market"] = cleaned_mkt[:10]
    return act

print("Benchmarking v63 candidate vs v62 across seeds 0-3...")
wins_v63 = 0
wins_v62 = 0
ties = 0
total_diff = 0
n_games = 0

for s in range(4):
    for swap in (False, True):
        env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": s, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
        p0, p1 = (v62.agent, v63_candidate) if swap else (v63_candidate, v62.agent)
        env.run([p0, p1])
        r_v63 = env.steps[-1][1 if swap else 0].reward or 0
        r_v62 = env.steps[-1][0 if swap else 1].reward or 0
        diff = r_v63 - r_v62
        total_diff += diff
        n_games += 1
        if diff > 0: wins_v63 += 1
        elif diff < 0: wins_v62 += 1
        else: ties += 1
        seat_str = f"s{s} ({'seat 1' if swap else 'seat 0'})"
        print(f"Seed {s} ({seat_str}): v63=${r_v63:,.0f} | v62=${r_v62:,.0f} | diff={diff:+,.0f}")

print(f"\nFinal vs v62: v63 {wins_v63}W - {ties}T - {wins_v62}L | Mean Margin: {total_diff/n_games:+,.0f}")

print("\nBenchmarking v63 candidate vs c95 across seeds 0-1...")
for s in (0, 1):
    for swap in (False, True):
        env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": s, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
        p0, p1 = (c95.agent, v63_candidate) if swap else (v63_candidate, c95.agent)
        env.run([p0, p1])
        r_v63 = env.steps[-1][1 if swap else 0].reward or 0
        r_c95 = env.steps[-1][0 if swap else 1].reward or 0
        diff = r_v63 - r_c95
        seat_str = f"s{s} ({'seat 1' if swap else 'seat 0'})"
        print(f"v63 vs c95 on {seat_str}: v63=${r_v63:,.0f} | c95=${r_c95:,.0f} | diff={diff:+,.0f}")
