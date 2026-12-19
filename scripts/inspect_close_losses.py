import json
import os

eids = [106775289, 106776619, 106783952]
for eid in eids:
    p = f"rivals/replays/v65/episode-{eid}-replay.json"
    if not os.path.exists(p):
        continue
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    steps = data["steps"]
    last = steps[-1]
    info = data.get("info", {})
    team_names = info.get("TeamNames", ["", ""])
    v_seat = 1 if "Bassel" in team_names[1] else 0
    opp_seat = 1 - v_seat
    
    obs = last[v_seat]["observation"]
    priv = obs.get("private", {})
    shed = priv.get("shed", {})
    invs = priv.get("inventories", [])
    mkt = obs.get("market", {})
    px = mkt.get("prices", {})
    
    rew_v = data["rewards"][v_seat]
    rew_opp = data["rewards"][opp_seat]
    deficit = rew_opp - rew_v
    
    unsold_shed_val = sum(int(shed.get(k, 0) or 0) * float(px.get(k, 0) or 0) for k in shed)
    unsold_worker_val = 0
    for inv in invs:
        unsold_worker_val += sum(int(inv.get(k, 0) or 0) * float(px.get(k, 0) or 0) for k in inv)
    
    print(f"=== Ep {eid} | Deficit: ${deficit:,.0f} ===")
    print(f"  v65: ${rew_v:,.0f} vs Opp: ${rew_opp:,.0f}")
    print(f"  Unsold Shed Value: ${unsold_shed_val:,.0f} | Items: {shed}")
    print(f"  Unsold Worker Hands Value: ${unsold_worker_val:,.0f} | Invs: {invs}")
    print(f"  End Market Prices: { {k: px.get(k) for k in ['MILK', 'WOOL', 'WHEAT', 'FERTILIZER', 'TOMATO', 'CARROT']} }\n")
