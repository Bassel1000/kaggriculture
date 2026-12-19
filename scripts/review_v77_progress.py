"""Analyze v77 live episodes and leaderboard performance."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUB = 56392634

raw_path = ROOT / f'rivals/episodes/tmp/v77_{SUB}.json'
raw = json.loads(raw_path.read_text())
rows = []
for wrapped in raw:
    ep = wrapped.get('episode') or wrapped
    agents = ep.get('agents') or []
    ours = [a for a in agents if a.get('submissionId') == SUB]
    others = [a for a in agents if a.get('submissionId') != SUB]
    if len(ours) != 1 or len(others) != 1:
        continue
    a, b = ours[0], others[0]
    if a.get('reward') is None or b.get('reward') is None:
        continue
    rows.append(dict(eid=ep['id'], seat=a.get('index', agents.index(a)),
                     reward=a['reward'], opp_reward=b['reward'],
                     margin=a['reward'] - b['reward'], score=a.get('updatedScore'),
                     opp_score=b.get('initialScore'), opp_sub=b.get('submissionId')))
rows.sort(key=lambda x: x['eid'])

def stats(arr):
    if not arr: return {}
    wins = sum(r['margin'] > 0 for r in arr)
    losses = sum(r['margin'] < 0 for r in arr)
    ties = sum(r['margin'] == 0 for r in arr)
    return dict(n=len(arr), wins=wins, losses=losses, ties=ties,
                win_rate=round(wins/len(arr)*100, 1),
                mean_margin=round(sum(r['margin'] for r in arr)/len(arr), 1),
                mean_opp_score=round(sum(r['opp_score'] or 0 for r in arr)/len(arr), 1),
                blowouts_gt_20k=sum(r['margin'] < -20000 for r in arr),
                close_losses_lt_5k=sum(-5000 <= r['margin'] < 0 for r in arr),
                mid_losses_5k_to_20k=sum(-20000 <= r['margin'] < -5000 for r in arr))

losses = sorted((r for r in rows if r['margin'] < 0), key=lambda r: r['margin'])
print("TOTAL MATCHES:", len(rows))
print("CURRENT SCORE:", rows[-1]['score'] if rows else "N/A")
print("PEAK SCORE:", max((r['score'] or 0 for r in rows), default="N/A"))
print("\nOVERALL STATS:")
print(json.dumps(stats(rows), indent=2))
print("\nLAST 30 STATS:")
print(json.dumps(stats(rows[-30:]), indent=2))
print("\nSEAT 0 STATS:")
print(json.dumps(stats([r for r in rows if r['seat'] == 0]), indent=2))
print("\nSEAT 1 STATS:")
print(json.dumps(stats([r for r in rows if r['seat'] == 1]), indent=2))

print("\nTOP 8 WORST LOSSES:")
for l in losses[:8]:
    print(f"  Ep {l['eid']}: seat{l['seat']} ${l['reward']:,} vs opp ${l['opp_reward']:,} (margin ${l['margin']:,}) | Opp Sub {l['opp_sub']} (Elo {l['opp_score']})")

out_file = ROOT / 'rivals/episodes/tmp/v77_review.json'
out_file.write_text(json.dumps(dict(summary=stats(rows), rows=rows), indent=2))
print(f"\nWrote summary to {out_file}")
