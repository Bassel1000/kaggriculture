import os
import json
from kaggle.api.kaggle_api_extended import KaggleApi

api = KaggleApi()
api.authenticate()

early_loss_eids = [
    106548962, # Match 8: v64 $41,620 vs Opp $44,169 (-2,549)
    106550810, # Match 10: v64 $122,904 vs Opp $126,427 (-3,523)
    106555530, # Match 16: v64 $61,274 vs Opp $65,744 (-4,470)
]

for eid in early_loss_eids:
    p = f"rivals/replays/v64/episode-{eid}-replay.json"
    if not os.path.exists(p):
        print(f"Downloading {eid}...")
        try:
            api.competition_episode_replay(eid, path="rivals/replays/v64")
            print(f"Downloaded {eid}")
        except Exception as e:
            print(f"Failed {eid}: {e}")

# Now let's compare v63 vs v64 on these replays
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build.main_v63 as v63
import build.main_v64 as v64

all_eps = json.load(open("rivals/episodes/v64/sub_56083003.json", encoding="utf-8"))
ep_seats = {}
for e in all_eps:
    ep_obj = e.get("episode") or e
    eid = str(ep_obj.get("id"))
    for i, a in enumerate(ep_obj.get("agents") or []):
        if a.get("submissionId") == 56083003:
            ep_seats[eid] = i

for eid in early_loss_eids:
    p = f"rivals/replays/v64/episode-{eid}-replay.json"
    if not os.path.exists(p):
        continue
    d = json.load(open(p, encoding='utf-8'))
    steps = d.get("steps", [])
    v_seat = ep_seats.get(str(eid))
    opp_seat = 1 - v_seat
    
    r_v = steps[-1][v_seat].get("reward") or 0
    r_o = steps[-1][opp_seat].get("reward") or 0
    
    diff_steps = []
    for s_idx in range(len(steps) - 1):
        obs = steps[s_idx][v_seat].get("observation")
        if not obs:
            continue
        a63 = v63.agent(obs)
        a64 = v64.agent(obs)
        if a63 != a64:
            diff_steps.append(s_idx)
            
    print(f"\nEp {eid}: v64=${r_v:,.0f} vs Opp=${r_o:,.0f} (diff {r_v - r_o:+,.0f})")
    print(f"   v63 vs v64 differ on {len(diff_steps)} steps: {diff_steps}")
