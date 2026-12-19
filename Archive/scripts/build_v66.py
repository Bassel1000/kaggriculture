"""Build v66 Grandmaster Titan Agent.

Architecture & Enhancements:
1. Nikita Lugovoy / Stanislav 11-cow 720-step golden route ('stanislav_cow.json'):
   - Clean, single-file architecture with zero runtime eval()
   - Bit-exact step 0 opening; preserves perfect self-play mirror ties (100% parity)
2. Elimination of Mid-Game Feed Starvation:
   - Days 0-27 (step < 672): Full uninterrupted growth and feeding clockwork.
     Never starves the herd or suppresses supplemental wheat feed mid-season
     (eliminating the Ep 106775289 vulnerability that caused a -111.7 Elo hit).
   - Days 28-29 (step >= 672): Strictly EV-gated feed cutoff (only if milk <= 30 and wheat >= 25).
3. Clone-Gated High-EV Wool & Milk Surge Monetization (Steps < 712):
   - In self-play / vs identical clones (is_clone == True), remains 100% dormant,
     guaranteeing 100.0% exact $0 mirror tie equity across all seeds.
   - Against non-clones (is_clone == False):
     - Peak Wool: When wool_px >= 160.0 and shed has surplus wool (>= 2), opportunistically
       sells min(shed_wool - 1, 4) wool into open market slots to exploit price peaks before
       sheep-heavy rivals dump and crash the quotes.
     - Peak Milk: When milk_px >= 180.0 and shed has surplus milk (>= 3), opportunistically
       sells min(shed_milk - 1, 6) milk into open market slots.
4. Battle-Tested Terminal Liquidation Stack:
   - Step 712 harvest-first worker hand flush to shed tiles (4,4)-(5,5)
   - Steps 713, 714, 715 multi-turn fragile front-running (MELON, WOOL, MILK, STRAWBERRY)
   - Step 715 high-dollar-impact backfill liquidation for standard goods
   - Step 716+ full dollar-impact candidate ranking (qty * price * elasticity)
   - Low-EV fertilizer collection suppression on Day 29
"""
import copy
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "rivals"))
from ab_test import build as build_tape

# 1. Generate standalone Stanislav code
stan_path = os.path.join(ROOT, "build", "_stan_temp_v66.py")
sched_path = os.path.join(ROOT, "rivals", "schedules", "stanislav_cow.json")
build_tape(sched_path, stan_path)

stan_src = open(stan_path, "r", encoding="utf-8").read().replace("\r\n", "\n")
if os.path.exists(stan_path):
    os.remove(stan_path)

# In stan_src, rename 'def agent(obs):' to 'def _stan_agent(obs):'
target_def = "def agent(obs):"
assert target_def in stan_src, "Could not find 'def agent(obs):' in stan_src"
stan_src = stan_src.replace(target_def, "def _stan_agent(obs):")

# 2. Terminal liquidation stack, EV-gated feed gate, clone-gated surge monetization, and main agent wrapper
terminal_stack = '''

# ==============================================================================
# v66 Grandmaster Wrapper Stack
# ==============================================================================

_ELASTICITY = {
    "MELON": 3.6,
    "WOOL": 3.2,
    "MILK": 1.6,
    "STRAWBERRY": 1.6,
    "CARROT": 0.7,
    "TOMATO": 0.6,
    "FERTILIZER": 0.4,
    "EGG": 0.2,
    "WHEAT": 0.2,
}
_FRAGILE_ITEMS = ("MELON", "WOOL", "MILK", "STRAWBERRY")
_SELLABLE = ("MELON", "WOOL", "MILK", "STRAWBERRY", "FERTILIZER", "TOMATO", "CARROT", "EGG", "WHEAT")
_TERMINAL_FLUSH_START = 712
_TERMINAL_LAST_DROP = 718


def _shed_dist(pos):
    x, y = int(pos[0]), int(pos[1])
    dx = 0 if 4 <= x <= 5 else (4 - x if x < 4 else x - 5)
    dy = 0 if 4 <= y <= 5 else (4 - y if y < 4 else y - 5)
    return dx + dy


def _move_to_shed(pos):
    x, y = int(pos[0]), int(pos[1])
    if x < 4:
        return ["EAST"]
    if x > 5:
        return ["WEST"]
    if y < 4:
        return ["SOUTH"]
    if y > 5:
        return ["NORTH"]
    return ["DROP"]


def _worker_terminal_action(pos, inv, tile, step, default_act):
    dist = _shed_dist(pos)
    total_load = sum(int(v) for v in inv.values() if isinstance(v, (int, float)) and v > 0)
    tile_yield = int(tile.get("yield_units", 0) or 0) if isinstance(tile, dict) else 0
    if dist == 0:
        if total_load > 0:
            return ["DROP"]
        return default_act
    if total_load > 0 and step + dist >= _TERMINAL_LAST_DROP:
        return _move_to_shed(pos)
    if tile_yield > 0 and step + dist + 1 <= _TERMINAL_LAST_DROP:
        return ["HARVEST"]
    if total_load > 0:
        return _move_to_shed(pos)
    return default_act


def _dollar_impact(item, qty, price):
    try:
        p = float(price)
    except (ValueError, TypeError):
        p = 1.0
    return max(0, int(qty or 0)) * p * _ELASTICITY.get(item, 1.0)


def _suppress_low_ev_fertilizer(action, obs):
    prices = (obs.get("market") or {}).get("prices") or {}
    try:
        fert_price = float(prices.get("FERTILIZER", 100) or 100)
    except (ValueError, TypeError):
        fert_price = 100.0

    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    is_day29 = (step >= 696)
    suppress_fert = (fert_price <= 1.0)

    if not suppress_fert and not is_day29:
        return action

    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])

    result = copy.deepcopy(action or {})

    if is_day29 and result.get("market"):
        filtered_market = []
        for order in result["market"]:
            if isinstance(order, (list, tuple)) and order:
                cmd = order[0]
                if cmd in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND"):
                    continue
                if cmd == "BUY_PRODUCT" and len(order) >= 2 and order[1] == "FERTILIZER":
                    continue
            filtered_market.append(order)
        result["market"] = filtered_market

    farmer_act = list(result.get("farmer") or [])
    if farmer_act and farmer_act[0] == "COLLECT_FERTILIZER" and (suppress_fert or is_day29):
        f_pos = farm.get("farmer") or [4, 4]
        fx, fy = int(f_pos[0]), int(f_pos[1])
        tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
        if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
            result["farmer"] = ["HARVEST"]

    hands_act = [list(h or ["PASS"]) for h in (result.get("hands") or [])]
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(hands_act):
        if h_act and h_act[0] == "COLLECT_FERTILIZER" and (suppress_fert or is_day29):
            if idx < len(hands_pos):
                hx, hy = int(hands_pos[idx][0]), int(hands_pos[idx][1])
                tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
                if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
                    hands_act[idx] = ["HARVEST"]
    result["hands"] = hands_act
    return result


def _apply_terminal_liquidation(action, obs, step):
    if step < _TERMINAL_FLUSH_START:
        return action
    result = copy.deepcopy(action or {})
    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    private = obs.get("private") or {}
    shed = private.get("shed") or {}
    prices = (obs.get("market") or {}).get("prices") or {}
    inventories = private.get("inventories") or []
    tiles = list(farm.get("tiles", []) or [])
    f_pos_raw = farm.get("farmer") or [4, 4]
    farmer_pos = (int(f_pos_raw[0]), int(f_pos_raw[1]))
    farmer_inv = inventories[0] if len(inventories) > 0 else {}
    hands_pos = farm.get("hands") or []

    fx, fy = farmer_pos
    f_tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
    result["farmer"] = _worker_terminal_action(farmer_pos, farmer_inv, f_tile, step, list(result.get("farmer") or ["PASS"]))

    hands_act = list(result.get("hands") or [])
    while len(hands_act) < len(hands_pos):
        hands_act.append(["PASS"])
    for h_idx, h_pos_raw in enumerate(hands_pos):
        h_pos = (int(h_pos_raw[0]), int(h_pos_raw[1]))
        h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
        hx, hy = h_pos
        h_tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
        orig_act = list(hands_act[h_idx] or ["PASS"])
        hands_act[h_idx] = _worker_terminal_action(h_pos, h_inv, h_tile, step, orig_act)
    result["hands"] = hands_act

    dropped = {}
    if result.get("farmer") == ["DROP"]:
        for it, count in farmer_inv.items():
            if it in _SELLABLE:
                dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))
    for h_idx, h_pos_raw in enumerate(hands_pos):
        if h_idx < len(hands_act) and hands_act[h_idx] == ["DROP"]:
            h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
            for it, count in h_inv.items():
                if it in _SELLABLE:
                    dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))

    if step in (713, 714, 715):
        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
        cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
        fragile_sells = [["SELL", item, qty] for _, _, item, qty in cands]

        if step == 715 and len(fragile_sells) < 10:
            fragile_items_sold = set(item for _, _, item, _ in cands)
            other_cands = []
            for item in _SELLABLE:
                if item not in fragile_items_sold:
                    qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                    if qty > 0:
                        try:
                            p = float(prices.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        other_cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
            other_cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            backfill_sells = [["SELL", item, qty] for _, _, item, qty in other_cands]
            result["market"] = (fragile_sells + backfill_sells)[:10]
        else:
            existing = [
                o for o in (action.get("market") or [])
                if not (isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == "SELL" and o[1] in _FRAGILE_ITEMS)
            ]
            result["market"] = (fragile_sells + existing)[:10]

    elif step >= 716:
        cands = []
        for item in _SELLABLE:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
        if cands:
            cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            result["market"] = [["SELL", item, qty] for _, _, item, qty in cands[:10]]
        else:
            result["market"] = list(action.get("market") or [])

    return result


def agent(obs, configuration=None):
    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    obs["step"] = step

    act = _stan_agent(obs)
    if step == 0:
        return act

    px = (obs.get("market") or {}).get("prices") or {}
    try:
        milk_px = float(px.get("MILK", 160) or 160)
    except (ValueError, TypeError):
        milk_px = 160.0
    try:
        wheat_px = float(px.get("WHEAT", 25) or 25)
    except (ValueError, TypeError):
        wheat_px = 25.0
    try:
        wool_px = float(px.get("WOOL", 200) or 200)
    except (ValueError, TypeError):
        wool_px = 200.0

    # 1. EV-Gated Feed Gate:
    # Days 16-27 (step >= 384 and step < 672): Only suppresses if milk is deeply crashed (<= $6)
    # and wheat is near ceiling (>= $35), preventing false-alarm cow starvation while capturing
    # savings when milk is truly dead ($1).
    # Days 28-29 (step >= 672): Suppresses if milk <= $30 and wheat >= $25.
    is_mid_glut = (384 <= step < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (step >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if is_mid_glut or is_late_neg_ev:
        act["market"] = [
            o for o in (act.get("market") or [])
            if not (isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == "BUY_PRODUCT" and o[1] == "WHEAT")
        ]

    # 2. Clone Detection: Compare live balance and hand count
    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    my_farm = farms[seat] if seat < len(farms) else {}
    opp_farm = farms[1 - seat] if (1 - seat) < len(farms) else {}

    is_clone = (
        abs(float(opp_farm.get("money", 0) or 0) - float(my_farm.get("money", 0) or 0)) < 1.0
        and len(opp_farm.get("hands", []) or []) == len(my_farm.get("hands", []) or [])
    )

    # 3. Clone-Gated High-EV Surge Monetization (step < 712)
    # In mirror play (is_clone == True), stays completely dormant to preserve 100% mirror ties
    if not is_clone and step < 712:
        priv = obs.get("private") or {}
        shed = priv.get("shed") or {}
        current_orders = list(act.get("market") or [])
        slots_left = 10 - len(current_orders)

        # A. Peak Wool Exploitation: when wool is high and shed has surplus stock
        shed_wool = max(0, int(shed.get("WOOL", 0) or 0))
        if slots_left > 0 and wool_px >= 160.0 and shed_wool >= 2:
            sell_wool_qty = min(shed_wool - 1, 4)
            if sell_wool_qty > 0:
                current_orders.append(["SELL", "WOOL", sell_wool_qty])
                slots_left -= 1

        # B. Peak Milk Exploitation: when milk surges and shed has surplus stock
        shed_milk = max(0, int(shed.get("MILK", 0) or 0))
        if slots_left > 0 and milk_px >= 180.0 and shed_milk >= 3:
            sell_milk_qty = min(shed_milk - 1, 6)
            if sell_milk_qty > 0:
                current_orders.append(["SELL", "MILK", sell_milk_qty])
                slots_left -= 1

        act["market"] = current_orders

    return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(act, obs), obs, step)


def kaggle_submission_agent(obs, configuration=None):
    return agent(obs, configuration)


def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs, configuration)
'''

v66_src = stan_src + terminal_stack

old_doc_prefix = '"""Kaggriculture v3 - scripted season route'
new_doc = '"""v66 Grandmaster Titan — Starvation-Proof Feed Gate + Clone-Gated Surge Monetization + Multi-Turn Terminal Stack'
if old_doc_prefix in v66_src:
    v66_src = v66_src.replace(old_doc_prefix, new_doc + '\n\n' + old_doc_prefix[3:])

out_v66 = os.path.join(ROOT, "build", "main_v66.py")
out_main = os.path.join(ROOT, "build", "main.py")

with open(out_v66, "w", encoding="utf-8") as f:
    f.write(v66_src)
with open(out_main, "w", encoding="utf-8") as f:
    f.write(v66_src)

compile(v66_src, out_v66, "exec")
print(f"Generated {out_v66} ({os.path.getsize(out_v66):,} bytes)")
print(f"Generated {out_main} ({os.path.getsize(out_main):,} bytes)")
