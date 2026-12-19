import os
import sys
import json
import requests

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    token = open(token_path).read().strip()
    os.environ["KAGGLE_API_TOKEN"] = token
else:
    token = os.environ.get("KAGGLE_API_TOKEN", "")

HEAD = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}
URL_EPS = "https://www.kaggle.com/api/i/competitions.EpisodeService/ListEpisodes"

sub_id = int(sys.argv[1]) if len(sys.argv) > 1 else 56186966
name = sys.argv[2] if len(sys.argv) > 2 else "v73"

os.makedirs("rivals/episodes/tmp", exist_ok=True)

print(f"Fetching episodes for {name} (submission {sub_id})...")
r = requests.post(URL_EPS, headers=HEAD, json={"submissionId": sub_id}, timeout=60)
if r.status_code != 200:
    print(f"Error {r.status_code}: {r.text[:500]}")
    sys.exit(1)

data = r.json()
episodes = data.get("episodes", [])
print(f"Total episodes found for {name}: {len(episodes)}")

with open(f"rivals/episodes/tmp/{name}_{sub_id}.json", "w", encoding="utf-8") as f:
    json.dump(episodes, f, indent=2)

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
            "state": ep_obj.get("state"),
        })

wins = [p for p in parsed if (p["v_reward"] or 0) > (p["opp_reward"] or 0)]
losses = [p for p in parsed if (p["v_reward"] or 0) < (p["opp_reward"] or 0)]
ties = [p for p in parsed if (p["v_reward"] or 0) == (p["opp_reward"] or 0) and p["v_reward"] is not None]

print(f"\n--- {name} Overall Summary ---")
print(f"Total Matches: {len(parsed)}")
print(f"Wins: {len(wins)}, Losses: {len(losses)}, Ties: {len(ties)}")
if parsed:
    scores_after = [p["v_score_after"] for p in parsed if p["v_score_after"] is not None]
    if scores_after:
        print(f"Latest Score: {scores_after[-1]:.1f} (Min: {min(scores_after):.1f}, Max: {max(scores_after):.1f})")
    avg_reward = sum((p['v_reward'] or 0) for p in parsed) / len(parsed)
    avg_opp_reward = sum((p['opp_reward'] or 0) for p in parsed) / len(parsed)
    print(f"Avg {name} Reward: {avg_reward:,.0f} vs Avg Opp Reward: {avg_opp_reward:,.0f} (Margin: {avg_reward - avg_opp_reward:+,.0f})")

    s0 = [p for p in parsed if p["v_idx"] == 0]
    s1 = [p for p in parsed if p["v_idx"] == 1]
    for label, arr in (("Seat 0", s0), ("Seat 1", s1)):
        w = sum(1 for p in arr if (p["v_reward"] or 0) > (p["opp_reward"] or 0))
        l = sum(1 for p in arr if (p["v_reward"] or 0) < (p["opp_reward"] or 0))
        t = len(arr) - w - l
        r_ = sum((p["v_reward"] or 0) for p in arr) / (len(arr) or 1)
        o_ = sum((p["opp_reward"] or 0) for p in arr) / (len(arr) or 1)
        print(f"{label}: {w}W-{t}T-{l}L ({w/(len(arr) or 1)*100:.1f}%), Avg: {r_:,.0f} vs {o_:,.0f} ({r_-o_:+,.0f})")

    print(f"\n--- Chronological Matches ---")
    for p in parsed:
        res = "WIN" if (p['v_reward'] or 0) > (p['opp_reward'] or 0) else ("LOSS" if (p['v_reward'] or 0) < (p['opp_reward'] or 0) else "TIE")
        diff = (p["v_reward"] or 0) - (p["opp_reward"] or 0)
        v_b = f"{p['v_score_before']:.1f}" if p['v_score_before'] is not None else "N/A"
        v_a = f"{p['v_score_after']:.1f}" if p['v_score_after'] is not None else "N/A"
        opp_b = f"{p['opp_score_before']:.1f}" if p['opp_score_before'] is not None else "N/A"
        v_rew = f"${p['v_reward']:,}" if p['v_reward'] is not None else "None"
        opp_rew = f"${p['opp_reward']:,}" if p['opp_reward'] is not None else "None"
        print(f"Ep {p['eid']}: seat{p['v_idx']} {name} ({v_rew}) vs Opp {p['opp_sub']} ({opp_rew}) [{res} {diff:+,.0f}] | Elo: {v_b} -> {v_a} (Opp: {opp_b}) | State: {p['state']}")
