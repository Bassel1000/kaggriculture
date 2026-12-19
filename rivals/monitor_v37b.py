# Pull the live rating trajectory for a Kaggriculture submission and print one line.
# Usage: ./.venv/Scripts/python.exe rivals/monitor_v37b.py [submissionId] [label]
# Defaults to v37b (sub 55748815). Prints ONE line: rating now, trend, W/T/L, pool.
import os, sys, json, statistics as st
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = int(sys.argv[1]) if len(sys.argv) > 1 else 55748815
LABEL = sys.argv[2] if len(sys.argv) > 2 else "v37b"

tok = open(os.path.expanduser("~/.kaggle/access_token")).read().strip()
HEAD = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json", "User-Agent": "curl/8.0"}
URL = "https://www.kaggle.com/api/i/competitions.EpisodeService/ListEpisodes"

r = requests.post(URL, headers=HEAD, json={"submissionId": SUB}, timeout=90)
if r.status_code == 429:
    print("HTTP 429 rate-limited")
    sys.exit(3)
r.raise_for_status()
eps = r.json().get("episodes", [])

games = []
for ep in eps:
    e = ep.get("episode") or ep
    agents = e.get("agents") or []
    me = next((a for a in agents if a.get("submissionId") == SUB), None)
    if not me or me.get("reward") is None:
        continue
    for a in agents:
        if a.get("submissionId") == SUB:
            continue
        games.append({"t": e.get("createTime") or "", "ours": me.get("reward"),
                      "theirs": a.get("reward"),
                      "my_upd": me.get("updatedScore"), "my_init": me.get("initialScore"),
                      "opp_init": a.get("initialScore"), "state": e.get("state")})
games.sort(key=lambda g: g["t"])

if not games:
    print(f"{LABEL} ({SUB}): no decided episodes yet")
    sys.exit(0)

dec = games
w = sum(1 for g in dec if g["ours"] > g["theirs"])
t = sum(1 for g in dec if g["ours"] == g["theirs"])
l = len(dec) - w - t
tail = [round(g["my_upd"], 1) for g in dec[-6:] if g["my_upd"] is not None]
cur = tail[-1] if tail else None
trend = ""
if len(tail) >= 3:
    d = tail[-1] - tail[0]
    trend = "rising" if d > 5 else ("falling" if d < -5 else "flat")
oi_l = [g["opp_init"] for g in dec if g["ours"] < g["theirs"] and g.get("opp_init")]
hi = sum(1 for g in dec if (g.get("opp_init") or 0) >= 1500)

print(f"{LABEL} ({SUB}): rating {cur} after {len(dec)} games | W{w} T{t} L{l} "
      f"({w/len(dec):.0%}) | last6 {tail} -> {trend} | losses vs ~{st.mean(oi_l):.0f}, "
      f"{hi} games vs >=1500")
