import json

with open("rivals/episodes/v65/sub_56097167.json") as f:
    raw_eps = json.load(f)

# Sort chronological
raw_eps_sorted = sorted(raw_eps, key=lambda x: (x.get("episode") or x).get("id"))

parsed = []
for idx, e in enumerate(raw_eps_sorted, 1):
    ep = e.get("episode") or e
    eid = ep.get("id")
    agents = ep.get("agents", [])
    v_idx = 0 if agents[0].get("submissionId") == 56097167 else 1
    opp_idx = 1 - v_idx
    v_a = agents[v_idx]
    opp_a = agents[opp_idx] if len(agents) > 1 else {}
    v_rew = v_a.get("reward") or 0
    opp_rew = opp_a.get("reward") or 0
    v_b = v_a.get("initialScore")
    v_aft = v_a.get("updatedScore")
    opp_b = opp_a.get("initialScore")
    opp_aft = opp_a.get("updatedScore")
    opp_sub = opp_a.get("submissionId")
    diff = v_rew - opp_rew
    res = "WIN" if diff > 0 else ("LOSS" if diff < 0 else "TIE")
    parsed.append({
        "match_num": idx,
        "eid": eid,
        "seat": v_idx,
        "v_rew": v_rew,
        "opp_rew": opp_rew,
        "diff": diff,
        "res": res,
        "v_b": v_b,
        "v_aft": v_aft,
        "delta": (v_aft - v_b) if (v_aft is not None and v_b is not None) else 0,
        "opp_sub": opp_sub,
        "opp_b": opp_b,
        "opp_aft": opp_aft
    })

print(f"=== CHRONOLOGICAL MATCH HISTORY ({len(parsed)} matches) ===")
for m in parsed:
    delta_val = m["delta"]
    delta_str = f"{delta_val:+.1f}" if m["v_b"] is not None else "init"
    v_aft_str = f"{m['v_aft']:.1f}" if m['v_aft'] is not None else "N/A"
    opp_b_str = f"{m['opp_b']:.1f}" if m['opp_b'] is not None else "N/A"
    print(f"M{m['match_num']:02d} | Ep {m['eid']} | Seat {m['seat']} | {m['res']:4s} ({m['diff']:+,d}) | v65: ${m['v_rew']:,} vs Opp {m['opp_sub']}: ${m['opp_rew']:,} | Elo: {v_aft_str} ({delta_str}) vs Opp: {opp_b_str}")

losses = [m for m in parsed if m["res"] == "LOSS"]
print(f"\n=== LOSS BREAKDOWN ({len(losses)} losses) ===")
for l in losses:
    delta_val = l["delta"]
    print(f"Match {l['match_num']:02d} (Ep {l['eid']}) | Seat {l['seat']} | Deficit: ${-l['diff']:,} | v65: ${l['v_rew']:,} vs Opp {l['opp_sub']}: ${l['opp_rew']:,} | Opp Elo: {l['opp_b']:.1f} | Elo Hit: {delta_val:+.1f}")

wins = [m for m in parsed if m["res"] == "WIN"]
print(f"\n=== SEAT BREAKDOWN ===")
s0 = [m for m in parsed if m["seat"] == 0]
s1 = [m for m in parsed if m["seat"] == 1]
s0_w = sum(1 for m in s0 if m["res"] == "WIN")
s1_w = sum(1 for m in s1 if m["res"] == "WIN")
print(f"Seat 0: {s0_w}W / {len(s0)-s0_w}L ({s0_w/len(s0)*100:.1f}%) | Avg margin: {sum(m['diff'] for m in s0)/len(s0):+,.0f}")
print(f"Seat 1: {s1_w}W / {len(s1)-s1_w}L ({s1_w/len(s1)*100:.1f}%) | Avg margin: {sum(m['diff'] for m in s1)/len(s1):+,.0f}")
