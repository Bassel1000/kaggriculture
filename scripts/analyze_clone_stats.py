import json

with open("rivals/episodes/v55/sub_55961991.json", "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 55961991

# Check all 60 replays for clone archetype
clone_matches = []
other_matches = []

for e in episodes:
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    agents = ep_obj.get("agents") or []
    v55_idx = 0 if agents[0].get("submissionId") == sub_id else 1
    opp_idx = 1 - v55_idx
    v55_a = agents[v55_idx]
    opp_a = agents[opp_idx]
    
    rep_path = f"rivals/replays/v55/episode-{eid}-replay.json"
    import os
    if not os.path.exists(rep_path):
        continue
    with open(rep_path, "r", encoding="utf-8") as rf:
        rep = json.load(rf)
    steps = rep.get("steps", [])
    
    # Check buys of opp
    opp_buys = {}
    for s in steps:
        m = s[opp_idx].get("action", {}).get("market", [])
        for act in m:
            if act[0] in ("BUY_PRODUCT", "BUY_SEED", "BUY_ANIMAL"):
                item = act[1]
                qty = act[2] if len(act) > 2 else 1
                opp_buys[item] = opp_buys.get(item, 0) + qty
            elif act[0] == "HIRE":
                opp_buys["HIRE"] = opp_buys.get("HIRE", 0) + 1
                
    diff = (v55_a.get("reward") or 0) - (opp_a.get("reward") or 0)
    is_clone = (opp_buys.get("COW") == 8 and opp_buys.get("SHEEP") == 4 and opp_buys.get("WHEAT") == 333)
    
    match_info = {
        "eid": eid,
        "seat": v55_idx,
        "v55_r": v55_a.get("reward") or 0,
        "opp_r": opp_a.get("reward") or 0,
        "diff": diff,
        "opp_sub": opp_a.get("submissionId"),
        "osb": opp_a.get("initialScore"),
        "opp_buys": opp_buys,
        "is_clone": is_clone
    }
    if is_clone:
        clone_matches.append(match_info)
    else:
        other_matches.append(match_info)

print(f"Total Clone matches: {len(clone_matches)}")
cw = sum(1 for m in clone_matches if m["diff"] > 0)
ct = sum(1 for m in clone_matches if m["diff"] == 0)
cl = sum(1 for m in clone_matches if m["diff"] < 0)
print(f"Clone record: {cw}W - {ct}T - {cl}L (Win Rate: {cw/len(clone_matches)*100:.1f}%)")

print("\nClone matches by seat:")
c_s0 = [m for m in clone_matches if m["seat"] == 0]
c_s0_w = sum(1 for m in c_s0 if m["diff"] > 0)
c_s0_l = sum(1 for m in c_s0 if m["diff"] < 0)
print(f"  Seat 0: {c_s0_w}W - {c_s0_l}L (of {len(c_s0)} games)")

c_s1 = [m for m in clone_matches if m["seat"] == 1]
c_s1_w = sum(1 for m in c_s1 if m["diff"] > 0)
c_s1_l = sum(1 for m in c_s1 if m["diff"] < 0)
print(f"  Seat 1: {c_s1_w}W - {c_s1_l}L (of {len(c_s1)} games)")

print(f"\nTotal Non-Clone matches: {len(other_matches)}")
ow = sum(1 for m in other_matches if m["diff"] > 0)
ot = sum(1 for m in other_matches if m["diff"] == 0)
ol = sum(1 for m in other_matches if m["diff"] < 0)
print(f"Non-Clone record: {ow}W - {ot}T - {ol}L (Win Rate: {ow/len(other_matches)*100:.1f}%)")

