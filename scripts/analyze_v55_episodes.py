import os
import json
import glob
from collections import defaultdict, Counter

# Load list of episodes
eps_file = "rivals/episodes/v55/sub_55961991.json"
with open(eps_file, "r", encoding="utf-8") as f:
    episodes = json.load(f)

sub_id = 55961991

rows = []
for e in episodes:
    ep_obj = e.get("episode") or e
    eid = ep_obj.get("id")
    agents = ep_obj.get("agents") or []
    v55_idx = None
    opp_idx = None
    for i, a in enumerate(agents):
        if a.get("submissionId") == sub_id:
            v55_idx = i
        else:
            opp_idx = i
    if v55_idx is not None:
        v55_a = agents[v55_idx]
        opp_a = agents[opp_idx] if opp_idx is not None else {}
        r_v55 = v55_a.get("reward") or 0
        r_opp = opp_a.get("reward") or 0
        diff = r_v55 - r_opp
        rows.append({
            "eid": eid,
            "seat": v55_idx,
            "v55_reward": r_v55,
            "opp_reward": r_opp,
            "diff": diff,
            "opp_sub": opp_a.get("submissionId"),
            "sb": v55_a.get("initialScore"),
            "sa": v55_a.get("updatedScore"),
            "osb": opp_a.get("initialScore"),
            "osa": opp_a.get("updatedScore"),
        })

rows.sort(key=lambda x: x["eid"])

print(f"=== V55 OVERALL RECORD ({len(rows)} games) ===")
wins = [r for r in rows if r["diff"] > 0]
ties = [r for r in rows if r["diff"] == 0]
losses = [r for r in rows if r["diff"] < 0]

print(f"Record: {len(wins)}W - {len(ties)}T - {len(losses)}L (Win Rate: {len(wins)/len(rows)*100:.1f}%)")

s0 = [r for r in rows if r["seat"] == 0]
s0_w = sum(1 for r in s0 if r["diff"] > 0)
s0_t = sum(1 for r in s0 if r["diff"] == 0)
s0_l = sum(1 for r in s0 if r["diff"] < 0)
print(f"Seat 0: {s0_w}W - {s0_t}T - {s0_l}L ({len(s0)} games, {s0_w/len(s0)*100:.1f}% WR)")

s1 = [r for r in rows if r["seat"] == 1]
s1_w = sum(1 for r in s1 if r["diff"] > 0)
s1_t = sum(1 for r in s1 if r["diff"] == 0)
s1_l = sum(1 for r in s1 if r["diff"] < 0)
print(f"Seat 1: {s1_w}W - {s1_t}T - {s1_l}L ({len(s1)} games, {s1_w/len(s1)*100:.1f}% WR)")

# Rating delta
total_delta = sum((r["sa"] - r["sb"]) for r in rows if r["sa"] is not None and r["sb"] is not None)
sb_0 = f"{rows[0]['sb']:.1f}" if rows[0]['sb'] is not None else "None"
sa_end = f"{rows[-1]['sa']:.1f}" if rows[-1]['sa'] is not None else "None"
print(f"Total Rating Delta over 60 games: {total_delta:+.1f} (from {sb_0} to {sa_end})")

# Loss breakdown
print("\n=== LOSS MARGIN BREAKDOWN ===")
micro_loss = [r for r in losses if -1000 <= r["diff"] < 0]
small_loss = [r for r in losses if -5000 <= r["diff"] < -1000]
big_loss = [r for r in losses if r["diff"] < -5000]

print(f"Micro-losses (diff within -$1,000): {len(micro_loss)} games")
for r in micro_loss:
    print(f"  Ep {r['eid']} (seat {r['seat']}): ${r['v55_reward']:,.0f} vs Opp {r['opp_sub']} (${r['opp_reward']:,.0f}) [Diff: ${r['diff']:+,.0f}] (Opp rating: {r['osb']:.1f})")

print(f"\nSmall-losses (-$1,000 to -$5,000): {len(small_loss)} games")
for r in small_loss:
    print(f"  Ep {r['eid']} (seat {r['seat']}): ${r['v55_reward']:,.0f} vs Opp {r['opp_sub']} (${r['opp_reward']:,.0f}) [Diff: ${r['diff']:+,.0f}] (Opp rating: {r['osb']:.1f})")

print(f"\nBig-losses (worse than -$5,000): {len(big_loss)} games")
for r in sorted(big_loss, key=lambda x: x["diff"]):
    print(f"  Ep {r['eid']} (seat {r['seat']}): ${r['v55_reward']:,.0f} vs Opp {r['opp_sub']} (${r['opp_reward']:,.0f}) [Diff: ${r['diff']:+,.0f}] (Opp rating: {r['osb']:.1f})")

# Win breakdown
print(f"\n=== WINS ({len(wins)} games) ===")
print(f"Average winning margin: +${sum(r['diff'] for r in wins)/len(wins):,.0f}")
print(f"Average losing margin: ${sum(r['diff'] for r in losses)/len(losses):,.0f}")

# Opponent frequency
opp_counter = Counter(r["opp_sub"] for r in rows)
print(f"\nMost common opponents:")
for opp, cnt in opp_counter.most_common(10):
    opp_matches = [r for r in rows if r["opp_sub"] == opp]
    w = sum(1 for r in opp_matches if r["diff"] > 0)
    l = sum(1 for r in opp_matches if r["diff"] < 0)
    avg_diff = sum(r["diff"] for r in opp_matches) / cnt
    osb_val = opp_matches[0]['osb']
    osb_s = f"{osb_val:.1f}" if osb_val is not None else "None"
    print(f"  Opp {opp}: {cnt} games ({w}W-{l}L, avg diff: ${avg_diff:+,.0f}) | Opp initial rating: {osb_s}")

