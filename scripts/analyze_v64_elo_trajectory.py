import json

with open("rivals/episodes/v64/sub_56083003.json", "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 56083003
parsed = []
for e in episodes:
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    agents = ep_obj.get("agents") or []
    v_idx = None
    opp_idx = None
    for i, a in enumerate(agents):
        if a.get("submissionId") == sub_id:
            v_idx = i
        else:
            opp_idx = i

    if v_idx is not None:
        v_agent = agents[v_idx]
        opp_agent = agents[opp_idx] if opp_idx is not None else {}
        parsed.append({
            "eid": eid,
            "v_idx": v_idx,
            "v_reward": v_agent.get("reward"),
            "opp_reward": opp_agent.get("reward"),
            "opp_sub": opp_agent.get("submissionId"),
            "v_score_before": v_agent.get("initialScore"),
            "v_score_after": v_agent.get("updatedScore"),
            "opp_score_before": opp_agent.get("initialScore"),
            "opp_score_after": opp_agent.get("updatedScore"),
            "state": ep_obj.get("state")
        })

# chronological order (earliest first)
parsed.reverse()

print(f"{'Idx':<3} | {'Ep':<10} | {'Res':<4} | {'v64 Rew':<9} | {'Opp Rew':<9} | {'v64 Elo':<17} | {'Opp Elo':<10} | {'Delta':<6}")
print("-" * 80)
for idx, p in enumerate(parsed):
    vr = p["v_reward"] or 0
    opr = p["opp_reward"] or 0
    res = "WIN" if vr > opr else ("LOSS" if vr < opr else "TIE")
    vb = p["v_score_before"] or 0
    va = p["v_score_after"] or 0
    delta = va - vb
    opb = p["opp_score_before"] or 0
    print(f"{idx+1:<3} | {p['eid']:<10} | {res:<4} | ${vr:<8,.0f} | ${opr:<8,.0f} | {vb:6.1f} -> {va:6.1f} | {opb:7.1f}  | {delta:+5.1f}")
