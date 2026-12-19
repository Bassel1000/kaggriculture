import json

path = "rivals/replays/v55/episode-104848679-replay.json"
rep = json.load(open(path))
steps = rep["steps"]

# v55 is Seat 1
print("=== SHED AND HARVEST ON DAY 28 AND 29 IN EP 104848679 ===")
for st in range(672, 720):
    s = steps[st]
    day = st // 24
    hour = st % 24
    shed0 = s[0]["observation"]["private"]["shed"]
    shed1 = s[1]["observation"]["private"]["shed"]
    act0 = s[0].get("action", {}).get("market", [])
    act1 = s[1].get("action", {}).get("market", [])
    str0 = shed0.get("STRAWBERRY", 0)
    str1 = shed1.get("STRAWBERRY", 0)
    if str0 != str1 or act0 or act1:
        print(f"St {st:3d} (D{day:2d} H{hour:2d}): shed straw P0={str0:2d}, P1={str1:2d} | act0={act0} | act1={act1}")

