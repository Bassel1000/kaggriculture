"""Normalize completed competitive episodes; select losses for replay review."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUB = 56284125
raw = json.loads((ROOT / 'rivals/episodes/tmp/v74_56284125.json').read_text())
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
                     margin=a['reward']-b['reward'], score=a.get('updatedScore'),
                     opp_score=b.get('initialScore'), opp_sub=b.get('submissionId')))
rows.sort(key=lambda x: x['eid'])
assert len({r['eid'] for r in rows}) == len(rows)

def stats(arr):
    return dict(n=len(arr), wins=sum(r['margin'] > 0 for r in arr),
                losses=sum(r['margin'] < 0 for r in arr), ties=sum(r['margin'] == 0 for r in arr),
                mean_margin=round(sum(r['margin'] for r in arr)/len(arr), 1),
                mean_opponent_score=round(sum(r['opp_score'] or 0 for r in arr)/len(arr), 1),
                blowouts=sum(r['margin'] < -20000 for r in arr))
losses = sorted((r for r in rows if r['margin'] < 0), key=lambda r: r['margin'])
selected = losses[:3] + sorted((r for r in losses if -6000 < r['margin'] < -1000), key=lambda r: -r['eid'])[:2]
report = dict(raw_count=len(raw), competitive_count=len(rows), latest_score=rows[-1]['score'],
              peak_score=max(r['score'] or 0 for r in rows), overall=stats(rows),
              last30=stats(rows[-30:]), last60=stats(rows[-60:]),
              seats={str(s): stats([r for r in rows if r['seat'] == s]) for s in (0, 1)},
              loss_bands={label: stats(a) for label, a in [
                  ('under_3k', [r for r in losses if r['margin'] >= -3000]),
                  ('3k_to_20k', [r for r in losses if -20000 <= r['margin'] < -3000]),
                  ('over_20k', [r for r in losses if r['margin'] < -20000])] if a},
              selected_replays=selected)
out = ROOT / 'rivals/episodes/tmp/v74_review.json'
out.write_text(json.dumps(dict(summary=report, rows=rows), indent=2))
print(json.dumps(report, indent=2))

if __name__ == '__main__':
    import sys
    if '--download' in sys.argv:
        # Use the existing authenticated Kaggle client; never print credentials.
        from kaggle.api.kaggle_api_extended import KaggleApi
        api = KaggleApi()
        api.authenticate()
        dest = ROOT / 'rivals/replays/v74'
        dest.mkdir(parents=True, exist_ok=True)
        for r in selected:
            eid = r['eid']
            if not (dest / f'episode-{eid}-replay.json').exists():
                api.competition_episode_replay(eid, path=str(dest))
            print('Replay:', eid)
