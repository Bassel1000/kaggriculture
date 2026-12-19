import json

path = "rivals/replays/v55/episode-104848679-replay.json"
rep = json.load(open(path))
steps = rep["steps"]

# Trace actual money delta step by step
print("=== STEPS WHERE MONEY CHANGED DIFFERENTLY BETWEEN P0 AND P1 ===")
cum_m0 = steps[0][0]["observation"]["farms"][0]["money"]
cum_m1 = steps[0][1]["observation"]["farms"][1]["money"]

for st in range(1, len(steps)):
    m0_before = steps[st-1][0]["observation"]["farms"][0]["money"]
    m1_before = steps[st-1][1]["observation"]["farms"][1]["money"]
    
    m0_after = steps[st][0]["observation"]["farms"][0]["money"]
    m1_after = steps[st][1]["observation"]["farms"][1]["money"]
    
    d0 = m0_after - m0_before
    d1 = m1_after - m1_before
    
    if d0 != d1:
        day = (st - 1) // 24
        hour = (st - 1) % 24
        a0 = steps[st-1][0].get("action", {}).get("market", [])
        a1 = steps[st-1][1].get("action", {}).get("market", [])
        print(f"Step {st-1:3d} (D{day:2d} H{hour:2d}) -> Step {st:3d}: P0 delta={d0:+8.1f} | P1 delta={d1:+8.1f} | Diff={d1-d0:+8.1f}")
        print(f"   P0 market: {a0}")
        print(f"   P1 market: {a1}")

print(f"\nFinal: P0 = {steps[-1][0]['observation']['farms'][0]['money']} | P1 = {steps[-1][1]['observation']['farms'][1]['money']}")
