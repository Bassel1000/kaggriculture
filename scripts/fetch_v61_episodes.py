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

sub_id = 56033266  # v61

os.makedirs("rivals/episodes/v61", exist_ok=True)
os.makedirs("rivals/replays/v61", exist_ok=True)

print(f"Fetching episodes for v61 (submission {sub_id})...")
r = requests.post(URL_EPS, headers=HEAD, json={"submissionId": sub_id}, timeout=60)
if r.status_code != 200:
    print(f"Error {r.status_code}: {r.text[:500]}")
    sys.exit(1)

data = r.json()
episodes = data.get("episodes", [])
print(f"Total episodes found for v61: {len(episodes)}")

with open("rivals/episodes/v61/sub_56033266.json", "w", encoding="utf-8") as f:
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
            "state": ep_obj.get("state")
        })

wins = [p for p in parsed if (p["v_reward"] or 0) > (p["opp_reward"] or 0)]
losses = [p for p in parsed if (p["v_reward"] or 0) < (p["opp_reward"] or 0)]
ties = [p for p in parsed if (p["v_reward"] or 0) == (p["opp_reward"] or 0) and p["v_reward"] is not None]

print(f"\n--- v61 Summary ---")
print(f"Total Matches: {len(parsed)}")
print(f"Wins: {len(wins)}, Losses: {len(losses)}, Ties: {len(ties)}")
if parsed:
    latest_score = parsed[-1]["v_score_after"]
    print(f"Latest v61 Score: {latest_score}")
    avg_reward = sum((p['v_reward'] or 0) for p in parsed) / len(parsed)
    avg_opp_reward = sum((p['opp_reward'] or 0) for p in parsed) / len(parsed)
    print(f"Avg v61 Reward: {avg_reward:.1f} vs Avg Opp Reward: {avg_opp_reward:.1f}")

for p in parsed:
    print(f"Ep {p['eid']}: seat{p['v_idx']} v61 (${p['v_reward']}) vs Opp {p['opp_sub']} (${p['opp_reward']}) | Score: {p['v_score_before']} -> {p['v_score_after']}")
