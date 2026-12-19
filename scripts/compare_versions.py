import os
import json
import requests

token_path = os.path.expanduser("~/.kaggle/access_token")
token = open(token_path).read().strip() if os.path.exists(token_path) else os.environ.get("KAGGLE_API_TOKEN", "")
HEAD = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
URL_EPS = "https://www.kaggle.com/api/i/competitions.EpisodeService/ListEpisodes"

subs = [
    ("v58", 55982160),
    ("v59", 55995564),
    ("v61", 56033266),
    ("v62", 56040528),
    ("v63", 56057136),
]

for name, sid in subs:
    r = requests.post(URL_EPS, headers=HEAD, json={"submissionId": sid}, timeout=60)
    if r.status_code != 200:
        continue
    data = r.json().get("episodes", [])
    parsed = []
    for e in data:
        ep_obj = e.get("episode") or e
        agents = ep_obj.get("agents") or []
        for i, a in enumerate(agents):
            if a.get("submissionId") == sid:
                opp_a = agents[1-i] if len(agents) > 1 else {}
                parsed.append({
                    "v_idx": i,
                    "v_rew": a.get("reward"),
                    "opp_rew": opp_a.get("reward"),
                    "v_score_after": a.get("updatedScore"),
                })
    if not parsed:
        continue
    # chronological
    parsed.reverse()
    valid = [p for p in parsed if p["v_rew"] is not None and p["opp_rew"] is not None]
    wins = sum(1 for p in valid if p["v_rew"] > p["opp_rew"])
    losses = sum(1 for p in valid if p["v_rew"] < p["opp_rew"])
    ties = len(valid) - wins - losses
    scores = [p["v_score_after"] for p in parsed if p["v_score_after"] is not None]
    curr_elo = scores[-1] if scores else 0
    peak_elo = max(scores) if scores else 0
    avg_rew = sum(p["v_rew"] for p in valid) / (len(valid) or 1)
    avg_opp = sum(p["opp_rew"] for p in valid) / (len(valid) or 1)
    
    s0 = [p for p in valid if p["v_idx"] == 0]
    s1 = [p for p in valid if p["v_idx"] == 1]
    s0_w = sum(1 for p in s0 if p["v_rew"] > p["opp_rew"])
    s1_w = sum(1 for p in s1 if p["v_rew"] > p["opp_rew"])
    
    print(f"\n=== {name} (Sub {sid}) ===")
    print(f"Matches: {len(valid)} | Record: {wins}W - {ties}T - {losses}L ({wins/(len(valid) or 1)*100:.1f}%)")
    print(f"Current Elo: {curr_elo:.1f} | Peak Elo: {peak_elo:.1f}")
    print(f"Avg Reward: ${avg_rew:,.0f} vs ${avg_opp:,.0f} (Margin: {avg_rew - avg_opp:+,.0f})")
    print(f"Seat 0: {s0_w}W/{len(s0)} ({s0_w/(len(s0) or 1)*100:.1f}%) | Seat 1: {s1_w}W/{len(s1)} ({s1_w/(len(s1) or 1)*100:.1f}%)")
