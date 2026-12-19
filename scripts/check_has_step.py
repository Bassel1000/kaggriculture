import json

path = "rivals/replays/v55/episode-104848679-replay.json"
with open(path, "r", encoding="utf-8") as f:
    rep = json.load(f)

steps = rep["steps"]
p0_has_step = [("step" in s[0].get("observation", {})) for s in steps]
p1_has_step = [("step" in s[1].get("observation", {})) for s in steps]

print(f"P0 has 'step' in {sum(p0_has_step)} / {len(steps)} steps")
print(f"P1 has 'step' in {sum(p1_has_step)} / {len(steps)} steps")

# Check what get_step(obs) returns for P0 vs P1!
def get_step(obs):
    raw = obs.get("step", None)
    if raw is not None: return int(raw or 0), False
    return int(obs.get("day", 0) * 24 + obs.get("hour", 0)), True

for st in [0, 1, 2, 3]:
    obs0 = steps[st][0]["observation"]
    obs1 = steps[st][1]["observation"]
    print(f"Step {st}: P0 get_step -> {get_step(obs0)} | P1 get_step -> {get_step(obs1)}")

