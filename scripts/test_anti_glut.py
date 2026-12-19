import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import kaggle_environments
import build.main_v62 as v62

# Let's define an agent that wraps v62's agent but intercepts market orders
def anti_glut_agent(obs, configuration=None):
    seat = 0 if obs.get("player") == 0 else (obs.get("player") or 0)
    farms = obs.get("farms", [{}, {}])
    opp_farm = farms[1 - seat] if len(farms) >= 2 else {}
    
    # Count opponent cows
    opp_cows = sum(1 for row in opp_farm.get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
    
    # My cows
    my_farm = farms[seat] if len(farms) >= 1 else {}
    my_cows = sum(1 for row in my_farm.get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
    
    # Prices
    mkt = obs.get("market", {})
    px = mkt.get("prices", {})
    milk_px = px.get("MILK", 160)
    wheat_px = px.get("WHEAT", 25)
    
    # Get base v62 action
    act = v62.agent(obs, configuration)
    
    # Filter market orders
    mkt_orders = act.get("market", [])
    new_mkt = []
    
    # If opponent has >= 2 cows or milk is below 110, cap my cows at 4
    cow_capped = (opp_cows >= 2 or milk_px < 110) and my_cows >= 4
    
    # If milk is collapsed (<= 20), don't buy wheat for feed
    wheat_gated = milk_px <= 20
    
    for o in mkt_orders:
        if not o:
            continue
        cmd = o[0]
        if cmd == "BUY_ANIMAL" and len(o) >= 2 and o[1] == "COW":
            if cow_capped:
                # Suppress extra cow purchase
                continue
        if cmd == "BUY_PRODUCT" and len(o) >= 2 and o[1] == "WHEAT":
            if wheat_gated:
                # Suppress wheat purchase when milk is worthless
                continue
        new_mkt.append(o)
        
    act["market"] = new_mkt
    return act

# Test anti_glut vs v62 on seed 0
print("Testing anti_glut vs v62 on seed 0...")
env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
env.run([anti_glut_agent, v62.agent])
print(f"Seed 0 (anti_glut seat 0 vs v62 seat 1): anti_glut = ${env.steps[-1][0].reward:,.0f} vs v62 = ${env.steps[-1][1].reward:,.0f} (Diff: {env.steps[-1][0].reward - env.steps[-1][1].reward:+,.0f})")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
env.run([v62.agent, anti_glut_agent])
print(f"Seed 0 (v62 seat 0 vs anti_glut seat 1): v62 = ${env.steps[-1][0].reward:,.0f} vs anti_glut = ${env.steps[-1][1].reward:,.0f} (Diff: {env.steps[-1][1].reward - env.steps[-1][0].reward:+,.0f})")
