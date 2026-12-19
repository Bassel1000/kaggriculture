import json

with open("rivals/episodes/v62/sub_56040528.json", "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 56040528

parsed = []
for e in episodes:
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    create_time = ep_obj.get("createTime")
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
            "time": create_time,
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

# Sort chronologically by eid
parsed.sort(key=lambda x: x["eid"])

wins = [p for p in parsed if (p["v_reward"] or 0) > (p["opp_reward"] or 0)]
losses = [p for p in parsed if (p["v_reward"] or 0) < (p["opp_reward"] or 0)]
ties = [p for p in parsed if (p["v_reward"] or 0) == (p["opp_reward"] or 0) and p["v_reward"] is not None]

print(f"=== v62 Performance Report (Submission 56040528) ===")
print(f"Total Matches: {len(parsed)}")
print(f"Record: {len(wins)}W - {len(ties)}T - {len(losses)}L ({len(wins)/len(parsed)*100:.1f}% Win Rate)")

valid_scores = [p["v_score_after"] for p in parsed if p["v_score_after"] is not None]
if valid_scores:
    latest_score = valid_scores[-1]
    peak_score = max(valid_scores)
    min_score = min(valid_scores)
    print(f"Latest Elo: {latest_score:.1f} | Peak Elo: {peak_score:.1f} | Initial/Min Elo: {min_score:.1f}")

avg_reward = sum((p['v_reward'] or 0) for p in parsed) / len(parsed)
avg_opp = sum((p['opp_reward'] or 0) for p in parsed) / len(parsed)
print(f"Overall Avg Reward: ${avg_reward:,.0f} vs Opponent Avg: ${avg_opp:,.0f} (Margin: {avg_reward - avg_opp:+,.0f})")

# Seat breakdown
s0 = [p for p in parsed if p["v_idx"] == 0]
s1 = [p for p in parsed if p["v_idx"] == 1]
s0_w = sum(1 for p in s0 if (p["v_reward"] or 0) > (p["opp_reward"] or 0))
s0_l = sum(1 for p in s0 if (p["v_reward"] or 0) < (p["opp_reward"] or 0))
s0_t = len(s0) - s0_w - s0_l
s0_r = sum((p["v_reward"] or 0) for p in s0) / (len(s0) or 1)
s0_opp = sum((p["opp_reward"] or 0) for p in s0) / (len(s0) or 1)

s1_w = sum(1 for p in s1 if (p["v_reward"] or 0) > (p["opp_reward"] or 0))
s1_l = sum(1 for p in s1 if (p["v_reward"] or 0) < (p["opp_reward"] or 0))
s1_t = len(s1) - s1_w - s1_l
s1_r = sum((p["v_reward"] or 0) for p in s1) / (len(s1) or 1)
s1_opp = sum((p["opp_reward"] or 0) for p in s1) / (len(s1) or 1)

print(f"\nSeat 0: {s0_w}W - {s0_t}T - {s0_l}L ({s0_w/(len(s0) or 1)*100:.1f}%), Avg: ${s0_r:,.0f} vs ${s0_opp:,.0f} ({s0_r - s0_opp:+,.0f})")
print(f"Seat 1: {s1_w}W - {s1_t}T - {s1_l}L ({s1_w/(len(s1) or 1)*100:.1f}%), Avg: ${s1_r:,.0f} vs ${s1_opp:,.0f} ({s1_r - s1_opp:+,.0f})")

# Elo progression in chunks
print(f"\n--- Elo Trajectory ---")
for i in range(0, len(parsed), 10):
    chunk = parsed[i:min(i+10, len(parsed))]
    ch_w = sum(1 for p in chunk if (p["v_reward"] or 0) > (p["opp_reward"] or 0))
    ch_l = sum(1 for p in chunk if (p["v_reward"] or 0) < (p["opp_reward"] or 0))
    end_elo = chunk[-1]["v_score_after"]
    print(f"Games {i+1:2d}-{i+len(chunk):2d}: {ch_w}W - {ch_l}L | Elo at end of window: {end_elo:.1f}")

# Big Losses (Margin <= -10,000)
big_losses = [p for p in losses if (p["v_reward"] or 0) - (p["opp_reward"] or 0) <= -10000]
print(f"\n--- Blowout Losses (<= -$10,000) [{len(big_losses)} games] ---")
for p in sorted(big_losses, key=lambda x: (x["v_reward"] or 0) - (x["opp_reward"] or 0)):
    diff = (p["v_reward"] or 0) - (p["opp_reward"] or 0)
    print(f"Ep {p['eid']}: seat{p['v_idx']} v62 (${p['v_reward']:,}) vs Opp {p['opp_sub']} (${p['opp_reward']:,}) diff {diff:+,.0f} | Opp Elo {p['opp_score_before']}")

# Narrow Losses (-10k < Margin < 0)
narrow_losses = [p for p in losses if (p["v_reward"] or 0) - (p["opp_reward"] or 0) > -10000]
print(f"\n--- Narrow Losses (> -$10,000) [{len(narrow_losses)} games] ---")
for p in sorted(narrow_losses, key=lambda x: (x["v_reward"] or 0) - (x["opp_reward"] or 0)):
    diff = (p["v_reward"] or 0) - (p["opp_reward"] or 0)
    print(f"Ep {p['eid']}: seat{p['v_idx']} v62 (${p['v_reward']:,}) vs Opp {p['opp_sub']} (${p['opp_reward']:,}) diff {diff:+,.0f} | Opp Elo {p['opp_score_before']}")
