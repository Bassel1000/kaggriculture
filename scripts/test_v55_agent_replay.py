import json
import importlib.util

spec = importlib.util.spec_from_file_location("built_v55", "build/main_v55.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

path = "rivals/replays/v55/episode-104901541-replay.json"
with open(path, "r", encoding="utf-8") as f:
    rep = json.load(f)

steps = rep["steps"]

print("=== Simulating v55 in Seat 1 with exact replay observations ===")
# In Kaggle environment, step 0 agent is called with steps[0][1]['observation']
for st in range(5):
    obs = steps[st][1]["observation"]
    action = mod.agent(obs)
    actual_next_action = steps[st+1][1]["action"]
    print(f"Turn {st}: agent returned action:")
    print(f"   Farmer: {action.get('farmer')}")
    print(f"   Hands:  {action.get('hands')}")
    print(f"   Market: {action.get('market')}")
    print(f"   Replay Step {st+1} actual executed action:")
    print(f"   Farmer: {actual_next_action.get('farmer')}")
    print(f"   Hands:  {actual_next_action.get('hands')}")
    print(f"   Market: {actual_next_action.get('market')}")
    print(f"   Match? {action == actual_next_action}")
