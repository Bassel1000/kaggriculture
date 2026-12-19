import json

with open("rivals/episodes/v63/sub_56057136.json", "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 56057136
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

valid = [p for p in parsed if p["opp_sub"] is not None and p["v_reward"] is not None and p["opp_reward"] is not None]
wins = [p for p in valid if p["v_reward"] > p["opp_reward"]]
losses = [p for p in valid if p["v_reward"] < p["opp_reward"]]
ties = [p for p in valid if p["v_reward"] == p["opp_reward"]]

print("=== v63 Submission 56057136 Performance Summary ===")
print(f"Total Matches: {len(parsed)} (Valid Head-to-Head: {len(valid)})")
print(f"Record: {len(wins)}W - {len(ties)}T - {len(losses)}L ({len(wins)/len(valid)*100:.1f}% Win Rate)")

if parsed:
    scores = [p["v_score_after"] for p in parsed if p["v_score_after"] is not None]
    if scores:
        print(f"Current Elo: {scores[-1]:.1f} | Peak Elo: {max(scores):.1f} | Min Elo: {min(scores):.1f}")
    
    avg_v = sum(p["v_reward"] for p in valid) / len(valid)
    avg_opp = sum(p["opp_reward"] for p in valid) / len(valid)
    print(f"Average Reward: ${avg_v:,.0f} vs Opponent: ${avg_opp:,.0f} (Net Margin: {avg_v - avg_opp:+,.0f})")

    s0 = [p for p in valid if p["v_idx"] == 0]
    s1 = [p for p in valid if p["v_idx"] == 1]
    
    s0_w = sum(1 for p in s0 if p["v_reward"] > p["opp_reward"])
    s0_l = sum(1 for p in s0 if p["v_reward"] < p["opp_reward"])
    s0_t = len(s0) - s0_w - s0_l
    s0_vr = sum(p["v_reward"] for p in s0) / (len(s0) or 1)
    s0_or = sum(p["opp_reward"] for p in s0) / (len(s0) or 1)

    s1_w = sum(1 for p in s1 if p["v_reward"] > p["opp_reward"])
    s1_l = sum(1 for p in s1 if p["v_reward"] < p["opp_reward"])
    s1_t = len(s1) - s1_w - s1_l
    s1_vr = sum(p["v_reward"] for p in s1) / (len(s1) or 1)
    s1_or = sum(p["opp_reward"] for p in s1) / (len(s1) or 1)

    print("\n--- Seat Breakdown ---")
    print(f"Seat 0: {s0_w}W - {s0_t}T - {s0_l}L ({s0_w/(len(s0) or 1)*100:.1f}%), Avg: ${s0_vr:,.0f} vs ${s0_or:,.0f} ({s0_vr - s0_or:+,.0f})")
    print(f"Seat 1: {s1_w}W - {s1_t}T - {s1_l}L ({s1_w/(len(s1) or 1)*100:.1f}%), Avg: ${s1_vr:,.0f} vs ${s1_or:,.0f} ({s1_vr - s1_or:+,.0f})")

print("\n--- Top Losses by Margin ---")
big_losses = sorted(losses, key=lambda x: x["v_reward"] - x["opp_reward"])
for p in big_losses[:15]:
    diff = p["v_reward"] - p["opp_reward"]
    print(f"Ep {p['eid']} | Seat {p['v_idx']} | v63: ${p['v_reward']:,} vs Opp {p['opp_sub']}: ${p['opp_reward']:,} | Diff: {diff:+,.0f} | Opp Elo: {p['opp_score_before']:.1f}")

print("\n--- Recent 10 Matches ---")
for p in valid[-10:]:
    res = "WIN" if p["v_reward"] > p["opp_reward"] else ("LOSS" if p["v_reward"] < p["opp_reward"] else "TIE")
    diff = p["v_reward"] - p["opp_reward"]
    print(f"Ep {p['eid']} | Seat {p['v_idx']} | {res:4s} {diff:+8,.0f} | v63: ${p['v_reward']:,} vs Opp {p['opp_sub']}: ${p['opp_reward']:,} | Elo: {p['v_score_after']:.1f}")
