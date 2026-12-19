import json

# Let's find an episode where v55 is seat 0 and one where v55 is seat 1
with open("rivals/episodes/v55/sub_55961991.json", "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 55961991

ep_s0 = None
ep_s1 = None

for e in episodes:
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    agents = ep_obj.get("agents") or []
    if agents[0].get("submissionId") == sub_id and ep_s0 is None:
        ep_s0 = eid
    if agents[1].get("submissionId") == sub_id and ep_s1 is None:
        ep_s1 = eid

print(f"v55 as seat 0: ep {ep_s0}")
print(f"v55 as seat 1: ep {ep_s1}")

def check_ep(eid, seat):
    path = f"rivals/replays/v55/episode-{eid}-replay.json"
    with open(path, "r", encoding="utf-8") as f:
        rep = json.load(f)
    steps = rep["steps"]
    print(f"\n=== Episode {eid} (v55 is Seat {seat}) ===")
    for st in range(5):
        s = steps[st]
        act_v55 = s[seat].get("action")
        act_opp = s[1-seat].get("action")
        obs_v55 = s[seat].get("observation")
        print(f"Step {st}: v55 action = {act_v55}")
        print(f"         opp action = {act_opp}")
        print(f"         v55 obs has 'step': {'step' in obs_v55}")

check_ep(ep_s0, 0)
check_ep(ep_s1, 1)
