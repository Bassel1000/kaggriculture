import json

path = "rivals/replays/v55/episode-104848679-replay.json"
with open(path, "r", encoding="utf-8") as f:
    rep = json.load(f)

# Track money and strawberry production over time
steps = rep["steps"]
for d in range(30):
    st = d * 24
    s = steps[st]
    f0 = s[1]["observation"]["farms"][0]
    f1 = s[1]["observation"]["farms"][1]
    m0 = f0["money"]
    m1 = f1["money"]
    print(f"Day {d:2d} (Step {st:3d}): P0 money={m0:8.0f} | P1 money={m1:8.0f} | diff={m1-m0:+6.0f}")

# Find any step where P0 and P1 took different actions
diff_steps = []
for st in range(len(steps)):
    s = steps[st]
    a0 = s[0].get("action", {})
    a1 = s[1].get("action", {})
    # compare farmer, hands, market
    if a0 != a1:
        diff_steps.append((st, a0, a1))

print(f"\nTotal steps with different actions: {len(diff_steps)}")
for st, a0, a1 in diff_steps[:25]:
    day = st // 24
    hour = st % 24
    print(f"Step {st:3d} (D{day:2d} H{hour:2d}):")
    print(f"  P0: {a0}")
    print(f"  P1: {a1}")

