import json
from collections import defaultdict

def dissect_titan(eid):
    rep = json.load(open(f"rivals/replays/v55/episode-{eid}-replay.json"))
    steps = rep["steps"]
    
    with open("rivals/episodes/v55/sub_55961991.json") as f:
        all_eps = json.load(f)
    seat = 0
    for e in all_eps:
        ep_obj = e.get("episode") or e
        if ep_obj.get("id") == eid:
            for i, a in enumerate(ep_obj.get("agents", [])):
                if a.get("submissionId") == 55961991:
                    seat = i
    opp_seat = 1 - seat
    
    print(f"\n=======================================================")
    print(f"DISSECTING TITAN MATCH: Ep {eid}")
    print(f"v55 is Seat {seat} (${steps[-1][seat]['reward']:,.0f}), Opp is Seat {opp_seat} (${steps[-1][opp_seat]['reward']:,.0f})")
    
    # Check animals over time (day 0, 5, 10, 15, 20, 25)
    for d in [0, 2, 5, 10, 15, 20, 25, 29]:
        st = d * 24
        s = steps[st]
        f_v = s[seat]["observation"]["farms"][seat]
        f_o = s[seat]["observation"]["farms"][opp_seat]
        m_v = f_v["money"]
        m_o = f_o["money"]
        c_v = len(f_v.get("cows", []))
        c_o = len(f_o.get("cows", []))
        s_v = len(f_v.get("sheep", []))
        s_o = len(f_o.get("sheep", []))
        h_v = len(f_v.get("hands", []))
        h_o = len(f_o.get("hands", []))
        print(f"Day {d:2d}: v55 [${m_v:7,.0f} | {c_v}C/{s_v}S | {h_v}H] vs Opp [${m_o:7,.0f} | {c_o}C/{s_o}S | {h_o}H]")
        
    # Check total crops harvested
    crops_v = defaultdict(int)
    crops_o = defaultdict(int)
    for s in steps:
        for p, d in ((seat, crops_v), (opp_seat, crops_o)):
            act = s[p].get("action", {}) or {}
            all_ops = [act.get("farmer", ["PASS"])] + (act.get("hands", []) or [])
            for op in all_ops:
                if isinstance(op, list) and op and op[0] == "PLANT":
                    d[op[1]] += 1
    print(f"\nv55 Total Plantings: {dict(crops_v)}")
    print(f"Opp Total Plantings: {dict(crops_o)}")

dissect_titan(104850466)
dissect_titan(104857232)
dissect_titan(104837497)
dissect_titan(104901541)
