import json

path = "rivals/replays/v55/episode-104901541-replay.json"
rep = json.load(open(path))
steps = rep["steps"]

# v55 is Seat 1, Opp is Seat 0
print("=== DAY 5 TO 15 TRANSACTIONS (Ep 104901541) ===")
for st in range(120, 360):
    s = steps[st]
    day = st // 24
    hour = st % 24
    a0 = s[0].get("action", {}).get("market", [])
    a1 = s[1].get("action", {}).get("market", [])
    if a0 or a1:
        m0 = s[0]["observation"]["farms"][0]["money"]
        m1 = s[1]["observation"]["farms"][1]["money"]
        print(f"D{day:2d} H{hour:2d} (st {st:3d}): Opp($ {m0:6,.0f}): {a0} | v55($ {m1:6,.0f}): {a1}")

