import json

with open("rivals/replays/v65/episode-106829872-replay.json") as f:
    d = json.load(f)

steps = d["steps"]
for s_idx, s in enumerate(steps):
    m0 = s[0].get("action", {}).get("market", [])
    for o in m0:
        if o and len(o) >= 2 and o[0] in ("BUY_ANIMAL", "BUY_LAND", "HIRE"):
            print(f"Step {s_idx:3d} (D{s_idx//24:02d} H{s_idx%24:02d}): {o}")
