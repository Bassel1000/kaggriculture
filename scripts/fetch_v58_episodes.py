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

sub_id = 55982160 # v58

os.makedirs("rivals/episodes/v58", exist_ok=True)
os.makedirs("rivals/replays/v58", exist_ok=True)

print(f"Fetching episodes for v58 (submission {sub_id})...")
r = requests.post(URL_EPS, headers=HEAD, json={"submissionId": sub_id}, timeout=60)
if r.status_code != 200:
    print(f"Error {r.status_code}: {r.text[:500]}")
    sys.exit(1)

data = r.json()
episodes = data.get("episodes", [])
print(f"Total episodes found for v58: {len(episodes)}")

with open("rivals/episodes/v58/sub_55982160.json", "w", encoding="utf-8") as f:
    json.dump(episodes, f, indent=2)

parsed = []
for e in episodes:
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
    
    if v58_idx is not None:
        v58_agent = agents[v58_idx]
        opp_agent = agents[opp_idx] if opp_idx is not None else {}
        parsed.append({
            "eid": eid,
            "v58_idx": v58_idx,
            "v58_reward": v58_agent.get("reward"),
            "opp_reward": opp_agent.get("reward"),
            "opp_sub": opp_agent.get("submissionId"),
            "v58_score_before": v58_agent.get("initialScore"),
            "v58_score_after": v58_agent.get("updatedScore"),
            "opp_score_before": opp_agent.get("initialScore"),
            "opp_score_after": opp_agent.get("updatedScore"),
            "state": ep_obj.get("state")
        })

wins = [p for p in parsed if (p["v58_reward"] or 0) > (p["opp_reward"] or 0)]
losses = [p for p in parsed if (p["v58_reward"] or 0) < (p["opp_reward"] or 0)]
ties = [p for p in parsed if (p["v58_reward"] or 0) == (p["opp_reward"] or 0) and p["v58_reward"] is not None]

print(f"\n--- v58 Summary ---")
print(f"Total Matches: {len(parsed)}")
print(f"Wins: {len(wins)}, Losses: {len(losses)}, Ties: {len(ties)}")
if parsed:
    latest_score = parsed[-1]["v58_score_after"]
    print(f"Latest v58 Score: {latest_score}")
    avg_reward = sum((p['v58_reward'] or 0) for p in parsed) / len(parsed)
    avg_opp_reward = sum((p['opp_reward'] or 0) for p in parsed) / len(parsed)
    print(f"Avg v58 Reward: {avg_reward:.1f} vs Avg Opp Reward: {avg_opp_reward:.1f}")

for p in parsed[-10:]:
    print(f"Ep {p['eid']}: v58 (${p['v58_reward']}) vs Opp {p['opp_sub']} (${p['opp_reward']}) | Score: {p['v58_score_before']} -> {p['v58_score_after']}")
