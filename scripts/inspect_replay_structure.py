import json

path = "rivals/replays/v55/episode-104848679-replay.json"
with open(path, "r", encoding="utf-8") as f:
    rep = json.load(f)

print("Top keys:", list(rep.keys()))
steps = rep.get("steps", [])
print(f"Number of steps: {len(steps)}")
print("Step 0 keys:", list(steps[0][0].keys()))
print("Step 0 action:", [s.get("action") for s in steps[0]])
print("Step 0 reward:", [s.get("reward") for s in steps[0]])
print("Step 0 observation keys:", list(steps[0][0].get("observation", {}).keys()))
if "observation" in steps[0][0]:
    obs = steps[0][0]["observation"]
    if "updates" in obs:
        print("Number of updates in step 0:", len(obs["updates"]))
        print("Sample updates:", obs["updates"][:10])

last_step = steps[-1]
print("Last step rewards:", [s.get("reward") for s in last_step])
print("Last step status:", [s.get("status") for s in last_step])
