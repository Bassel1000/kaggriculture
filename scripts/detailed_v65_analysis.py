import os
import json
from datetime import datetime

with open("rivals/episodes/v65/sub_56097167.json", "r", encoding="utf-8") as f:
    eps = json.load(f)

# Sort chronological by id
eps.sort(key=lambda x: (x.get("episode") or x).get("id"))

sub_id = 56097167

parsed = []
for idx, e in enumerate(eps, 1):
    ep = e.get("episode") or e
    eid = ep.get("id")
    create_time = ep.get("createTime") or ""
    agents = ep.get("agents", [])
    v_idx = 0 if agents[0].get("submissionId") == sub_id else 1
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
        "num": idx,
        "eid": eid,
        "time": create_time,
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

print(f"Total Matches: {len(parsed)}")
if parsed:
    print(f"Time span: {parsed[0]['time']} -> {parsed[-1]['time']}")

# Filter matches from the last 7 hours vs earlier
# Find timestamp of 7 hours ago relative to latest match or UTC
latest_dt = None
for m in reversed(parsed):
    if m["time"]:
        try:
            # e.g. 2026-09-08T18:00:00Z or similar
            cleaned = m["time"].replace("Z", "+00:00")
            latest_dt = datetime.fromisoformat(cleaned)
            break
        except Exception:
            pass

print(f"Latest match timestamp: {latest_dt}")

print("\n=== COMPLETE CHRONOLOGICAL MATCH LOG ===")
for m in parsed:
    t_str = m["time"][:19].replace("T", " ") if m["time"] else "Unknown"
    delta_str = f"{m['delta']:+.1f}" if m["v_b"] is not None else "init"
    v_aft_str = f"{m['v_aft']:.1f}" if m['v_aft'] is not None else "N/A"
    opp_b_str = f"{m['opp_b']:.1f}" if m['opp_b'] is not None else "N/A"
    print(f"M{m['num']:02d} | {t_str} | S{m['seat']} | {m['res']:4s} ({m['diff']:+,d}) | v65: ${m['v_rew']:,} vs Opp {m['opp_sub']}: ${m['opp_rew']:,} | Elo: {v_aft_str} ({delta_str}) vs Opp: {opp_b_str}")

# Summary stats
wins = [m for m in parsed if m["res"] == "WIN"]
losses = [m for m in parsed if m["res"] == "LOSS"]
ties = [m for m in parsed if m["res"] == "TIE"]

def print_phase_stats(matches, title):
    w = sum(1 for p in matches if p["res"] == "WIN")
    l = sum(1 for p in matches if p["res"] == "LOSS")
    t = len(matches) - w - l
    avg_v = sum(p["v_rew"] for p in matches) / (len(matches) or 1)
    avg_opp = sum(p["opp_rew"] for p in matches) / (len(matches) or 1)
    s0 = [p for p in matches if p["seat"] == 0]
    s1 = [p for p in matches if p["seat"] == 1]
    s0_w = sum(1 for p in s0 if p["res"] == "WIN")
    s1_w = sum(1 for p in s1 if p["res"] == "WIN")
    s0_m = sum(p["diff"] for p in s0) / (len(s0) or 1)
    s1_m = sum(p["diff"] for p in s1) / (len(s1) or 1)
    start_elo = matches[0]["v_b"] if matches[0]["v_b"] is not None else 600.0
    end_elo = matches[-1]["v_aft"]
    print(f"\n--- {title} ({len(matches)} matches) ---")
    print(f"Elo Trajectory: {start_elo:.1f} -> {end_elo:.1f} (Net: {end_elo - start_elo:+.1f})")
    print(f"Record: {w}W - {t}T - {l}L ({w/len(matches)*100:.1f}% WR)")
    print(f"Avg Margin: {avg_v - avg_opp:+,.0f} ($ {avg_v:,.0f} vs ${avg_opp:,.0f})")
    print(f"Seat 0: {s0_w}W / {len(s0)-s0_w}L ({s0_w/(len(s0) or 1)*100:.1f}%) | Avg margin: {s0_m:+,.0f}")
    print(f"Seat 1: {s1_w}W / {len(s1)-s1_w}L ({s1_w/(len(s1) or 1)*100:.1f}%) | Avg margin: {s1_m:+,.0f}")

print("\n=== PROGRESS PHASES BREAKDOWN ===")
print_phase_stats(parsed[:20], "Phase 1: Initial Calibration (Matches 1-20, ~7+ hours ago)")
print_phase_stats(parsed[20:], "Phase 2: Last 7 Hours (Matches 21-59)")
print_phase_stats(parsed, "Total Cumulative (Matches 1-59)")

# Loss analysis: Deficits and Opponent tiers
print("\n=== LOSSES ANALYSIS ===")
losses.sort(key=lambda x: x["diff"])
for l in losses:
    delta_str = f"{l['delta']:+.1f}"
    print(f"M{l['num']:02d} | Ep {l['eid']} | Seat {l['seat']} | Deficit: ${-l['diff']:,} | v65: ${l['v_rew']:,} vs Opp {l['opp_sub']}: ${l['opp_rew']:,} | Opp Elo: {l['opp_b']:.1f} | Delta: {delta_str}")
