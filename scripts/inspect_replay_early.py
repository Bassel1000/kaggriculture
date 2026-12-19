import json

path = "rivals/replays/v55/episode-104848679-replay.json"
with open(path, "r", encoding="utf-8") as f:
    rep = json.load(f)

steps = rep["steps"]
for st in range(5):
    s = steps[st]
    print(f"\n--- STEP {st} in replay ---")
    for p in range(2):
        act = s[p].get("action")
        obs = s[p].get("observation")
        has_step = "step" in obs if obs else False
        day = obs.get("day") if obs else None
        hour = obs.get("hour") if obs else None
        print(f"P{p}: action={act} | obs.has_step={has_step} | day={day}, hour={hour}")

