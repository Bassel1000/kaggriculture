import json, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Let's inspect the dollar difference in sales between v63 and v64 at terminal steps
# For each replay, let's see how much money was gained in steps 713..719
for p in sorted(glob.glob("rivals/replays/v64/episode-*-replay.json")):
    d = json.load(open(p, encoding='utf-8'))
    steps = d.get("steps", [])
    eid = os.path.basename(p).split("-")[1]
    
    # We want to check the money at step 712 vs step 719 for v64
    # In sub_56083003.json, find v_seat
    # Let's find v_seat from rewards
    r0 = steps[-1][0].get("reward") or 0
    r1 = steps[-1][1].get("reward") or 0
    # check sub_56083003.json
    all_eps = json.load(open("rivals/episodes/v64/sub_56083003.json", encoding="utf-8"))
    v_seat = None
    for e in all_eps:
        ep_obj = e.get("episode") or e
        if str(ep_obj.get("id")) == str(eid):
            for i, a in enumerate(ep_obj.get("agents") or []):
                if a.get("submissionId") == 56083003:
                    v_seat = i
            break
            
    m712 = (steps[712][0].get("observation") or {}).get("farms", [{}, {}])[v_seat].get("money", 0)
    m719 = (steps[719][0].get("observation") or {}).get("farms", [{}, {}])[v_seat].get("money", 0)
    final_rew = steps[-1][v_seat].get("reward") or 0
    opp_rew = steps[-1][1-v_seat].get("reward") or 0
    diff = final_rew - opp_rew
    print(f"Ep {eid}: Final v64=${final_rew:,.0f}, Opp=${opp_rew:,.0f} (diff {diff:+,.0f}) | Terminal Gain (712->End): ${final_rew - m712:,.0f}")
