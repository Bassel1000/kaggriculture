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

sub_id = 56040528  # v62

os.makedirs("rivals/episodes/v62", exist_ok=True)
os.makedirs("rivals/replays/v62", exist_ok=True)

print(f"Fetching episodes for v62 (submission {sub_id})...")
r = requests.post(URL_EPS, headers=HEAD, json={"submissionId": sub_id}, timeout=60)
if r.status_code != 200:
    print(f"Error {r.status_code}: {r.text[:500]}")
    sys.exit(1)

data = r.json()
episodes = data.get("episodes", [])
print(f"Total episodes found for v62: {len(episodes)}")

with open("rivals/episodes/v62/sub_56040528.json", "w", encoding="utf-8") as f:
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

print(f"\n--- v62 Overall Summary ---")
print(f"Total Matches: {len(parsed)}")
print(f"Wins: {len(wins)}, Losses: {len(losses)}, Ties: {len(ties)}")
if parsed:
    latest_score = parsed[-1]["v_score_after"]
    min_score = min(p["v_score_after"] for p in parsed if p["v_score_after"] is not None)
    max_score = max(p["v_score_after"] for p in parsed if p["v_score_after"] is not None)
    print(f"Latest Score: {latest_score:.1f} (Min: {min_score:.1f}, Max: {max_score:.1f})")
    avg_reward = sum((p['v_reward'] or 0) for p in parsed) / len(parsed)
    avg_opp_reward = sum((p['opp_reward'] or 0) for p in parsed) / len(parsed)
    print(f"Avg v62 Reward: {avg_reward:,.0f} vs Avg Opp Reward: {avg_opp_reward:,.0f} (Margin: {avg_reward - avg_opp_reward:+,.0f})")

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

    print(f"\nSeat 0: {s0_w}W - {s0_t}T - {s0_l}L ({s0_w/(len(s0) or 1)*100:.1f}%), Avg: {s0_r:,.0f} vs {s0_opp:,.0f} ({s0_r - s0_opp:+,.0f})")
    print(f"Seat 1: {s1_w}W - {s1_t}T - {s1_l}L ({s1_w/(len(s1) or 1)*100:.1f}%), Avg: {s1_r:,.0f} vs {s1_opp:,.0f} ({s1_r - s1_opp:+,.0f})")

print(f"\n--- Loss Details ---")
for p in sorted(losses, key=lambda x: (x["v_reward"] or 0) - (x["opp_reward"] or 0)):
    diff = (p["v_reward"] or 0) - (p["opp_reward"] or 0)
    v_rew = f"${p['v_reward']:,}" if p['v_reward'] is not None else "None"
    opp_rew = f"${p['opp_reward']:,}" if p['opp_reward'] is not None else "None"
    v_b = f"{p['v_score_before']:.0f}" if p['v_score_before'] is not None else "N/A"
    v_a = f"{p['v_score_after']:.0f}" if p['v_score_after'] is not None else "N/A"
    opp_b = f"{p['opp_score_before']:.0f}" if p['opp_score_before'] is not None else "N/A"
    print(f"Ep {p['eid']}: seat{p['v_idx']} v62 ({v_rew}) vs Opp {p['opp_sub']} ({opp_rew}) diff {diff:+,.0f} | State: {p['state']} | Elo {v_b}->{v_a} (Opp Elo {opp_b})")

print(f"\n--- All Episodes Chronological ---")
for p in parsed:
    res = "WIN" if (p['v_reward'] or 0) > (p['opp_reward'] or 0) else ("LOSS" if (p['v_reward'] or 0) < (p['opp_reward'] or 0) else "TIE")
    diff = (p["v_reward"] or 0) - (p["opp_reward"] or 0)
    v_after = f"{p['v_score_after']:.0f}" if p['v_score_after'] is not None else "N/A"
    opp_before = f"{p['opp_score_before']:.0f}" if p['opp_score_before'] is not None else "N/A"
    v_rew = f"${p['v_reward']:,}" if p['v_reward'] is not None else "None"
    opp_rew = f"${p['opp_reward']:,}" if p['opp_reward'] is not None else "None"
    print(f"Ep {p['eid']}: seat{p['v_idx']} v62 ({v_rew}) vs Opp {p['opp_sub']} ({opp_rew}) [{res} {diff:+,.0f}] | State: {p['state']} | Elo -> {v_after} (Opp {opp_before})")
