import json

raw_eps = json.load(open('rivals/episodes/v58/sub_55982160.json', encoding='utf-8'))
sub_id = 55982160

# Order chronological (oldest to newest)
eps = list(reversed(raw_eps))

records = []
for idx, e in enumerate(eps):
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    agents = ep_obj.get("agents") or []
    v58_idx = None
    opp_idx = None
    for i, a in enumerate(agents):
        if a.get("submissionId") == sub_id:
            v58_idx = i
        else:
            opp_idx = i
    
    if v58_idx is None:
        continue
    
    v58_agent = agents[v58_idx]
    opp_agent = agents[opp_idx] if opp_idx is not None else {}
    
    v58_reward = v58_agent.get("reward")
    opp_reward = opp_agent.get("reward")
    opp_sub = opp_agent.get("submissionId")
    v58_score_before = v58_agent.get("initialScore")
    v58_score_after = v58_agent.get("updatedScore")
    opp_score_before = opp_agent.get("initialScore")
    
    records.append({
        "match_num": idx + 1,
        "eid": eid,
        "seat": v58_idx,
        "v58_reward": v58_reward,
        "opp_reward": opp_reward,
        "opp_sub": opp_sub,
        "v58_before": v58_score_before,
        "v58_after": v58_score_after,
        "opp_before": opp_score_before,
        "win": (v58_reward or 0) > (opp_reward or 0) if opp_reward is not None else True,
        "margin": ((v58_reward or 0) - (opp_reward or 0)) if opp_reward is not None else 0
    })

# Filter out validation match
competitive = [r for r in records if r["opp_sub"] is not None]

wins = [r for r in competitive if r["win"]]
losses = [r for r in competitive if not r["win"]]

scores = [r["v58_after"] for r in competitive if r["v58_after"] is not None]
peak_score = max(scores) if scores else 600
current_score = scores[-1] if scores else 600

print("="*60)
print(f"V58 PERFORMANCE AUDIT ({len(competitive)} Competitive Matches)")
print("="*60)
print(f"Current Rating: {current_score:.1f} | Peak Rating: {peak_score:.1f}")
print(f"Record: {len(wins)}W - {len(losses)}L ({len(wins)/len(competitive)*100:.1f}% Win Rate)")
avg_w_reward = sum(r['v58_reward'] for r in wins)/len(wins) if wins else 0
avg_l_reward = sum(r['v58_reward'] for r in losses)/len(losses) if losses else 0
print(f"Avg Reward in Wins: ${avg_w_reward:.0f} | Avg Reward in Losses: ${avg_l_reward:.0f}")

# Seat breakdown
s0 = [r for r in competitive if r["seat"] == 0]
s1 = [r for r in competitive if r["seat"] == 1]
s0_wins = [r for r in s0 if r["win"]]
s1_wins = [r for r in s1 if r["win"]]
print(f"Seat 0 Record: {len(s0_wins)}W - {len(s0)-len(s0_wins)}L ({len(s0_wins)/len(s0)*100:.1f}%) | Avg Reward: ${sum(r['v58_reward'] for r in s0)/len(s0):.0f}")
print(f"Seat 1 Record: {len(s1_wins)}W - {len(s1)-len(s1_wins)}L ({len(s1_wins)/len(s1)*100:.1f}%) | Avg Reward: ${sum(r['v58_reward'] for r in s1)/len(s1):.0f}")

print("\n--- OPPONENTS BY MATCH COUNT & LOSSES ---")
opp_stats = {}
for r in competitive:
    s = r["opp_sub"]
    if s not in opp_stats:
        opp_stats[s] = {"matches": 0, "wins": 0, "losses": 0, "opp_score": r["opp_before"], "eids": [], "margins": []}
    opp_stats[s]["matches"] += 1
    if r["win"]:
        opp_stats[s]["wins"] += 1
    else:
        opp_stats[s]["losses"] += 1
    opp_stats[s]["eids"].append(r["eid"])
    opp_stats[s]["margins"].append(r["margin"])

# Sort by losses desc
sorted_opps = sorted(opp_stats.items(), key=lambda x: (x[1]["losses"], x[1]["matches"]), reverse=True)
for sub, st in sorted_opps[:10]:
    avg_margin = sum(st["margins"]) / len(st["margins"])
    print(f"Opp Sub {sub} (Rating ~{st['opp_score']:.0f}): {st['wins']}W - {st['losses']}L | Avg Margin: ${avg_margin:+0.0f} | Replays: {st['eids'][:3]}")

print("\n--- RECENT 10 MATCHES ---")
for r in competitive[-10:]:
    result = "WIN" if r["win"] else "LOSS"
    print(f"Match #{r['match_num']} (Ep {r['eid']}): {result} vs {r['opp_sub']} (Seat {r['seat']}) | ${r['v58_reward']} vs ${r['opp_reward']} (Margin: {r['margin']:+d}) | Elo: {r['v58_before']:.1f} -> {r['v58_after']:.1f}")
