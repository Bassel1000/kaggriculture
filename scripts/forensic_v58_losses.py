import json
import os

eids = [105156124, 105152607, 105158740, 105154072, 105167373, 105214042]
sub_id = 55982160

for eid in eids:
    path = f"rivals/replays/v58/episode-{eid}-replay.json"
    if not os.path.exists(path):
        continue
    data = json.load(open(path, encoding='utf-8'))
    steps = data.get("steps", [])
    if not steps:
        continue
    
    last_step = steps[-1]
    r0 = last_step[0].get("reward", 0)
    r1 = last_step[1].get("reward", 0)
    
    # Check agent 0 vs agent 1
    # step 1 action
    p0_act0 = steps[1][0].get("action") or {}
    p1_act0 = steps[1][1].get("action") or {}
    
    # step 2 action
    p0_act1 = steps[2][0].get("action") or {} if len(steps) > 2 else {}
    p1_act1 = steps[2][1].get("action") or {} if len(steps) > 2 else {}
    
    obs1 = steps[1][0].get("observation", {})
    farms1 = obs1.get("farms", [{}, {}])
    p0_m1 = farms1[0].get("money")
    p1_m1 = farms1[1].get("money")
    
    sales = [{ }, { }]
    buys = [{ }, { }]
    hires_count = [0, 0]
    
    for s_idx in range(1, len(steps)):
        for p in (0, 1):
            act = steps[s_idx][p].get("action") or {}
            mkt = act.get("market") or []
            for order in mkt:
                if not order:
                    continue
                cmd = order[0]
                if cmd == "HIRE":
                    hires_count[p] += 1
                elif len(order) >= 3:
                    item, qty = order[1], order[2]
                    if cmd == "SELL":
                        sales[p][item] = sales[p].get(item, 0) + qty
                    elif cmd in ("BUY_PRODUCT", "BUY_SEED", "BUY_ANIMAL"):
                        buys[p][item] = buys[p].get(item, 0) + qty
    
    # Liquidation check at steps 715-719
    liq = [{ }, { }]
    for s_idx in range(max(1, len(steps)-5), len(steps)):
        for p in (0, 1):
            act = steps[s_idx][p].get("action") or {}
            mkt = act.get("market") or []
            for order in mkt:
                if len(order) >= 3 and order[0] == "SELL":
                    liq[p][order[1]] = liq[p].get(order[1], 0) + order[2]
                    
    print("="*78)
    print(f"EPISODE {eid} | P0 Reward: ${r0:,.0f} | P1 Reward: ${r1:,.0f} | Margin (P0-P1): ${r0-r1:+,.0f}")
    print(f"  P0 Step 0: money_step1=${p0_m1} orders={p0_act0.get('market')}")
    print(f"  P1 Step 0: money_step1=${p1_m1} orders={p1_act0.get('market')}")
    print(f"  P0 Step 1: orders={p0_act1.get('market')}")
    print(f"  P1 Step 1: orders={p1_act1.get('market')}")
    print(f"  P0 Hires: {hires_count[0]} | P1 Hires: {hires_count[1]}")
    print(f"  P0 Buys: {dict(sorted(buys[0].items()))}")
    print(f"  P1 Buys: {dict(sorted(buys[1].items()))}")
    print(f"  P0 Sales: {dict(sorted(sales[0].items()))}")
    print(f"  P1 Sales: {dict(sorted(sales[1].items()))}")
    print(f"  P0 Liquidation (715-719): {liq[0]}")
    print(f"  P1 Liquidation (715-719): {liq[1]}")
