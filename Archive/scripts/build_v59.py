"""Build v59: Multi-Route Meta Agent with Elasticity Liquidation, Seat 1 Front-Running, Terminal Hand Flush, and Low-EV Fertilizer Suppression."""
import copy
import hashlib
import os
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v58_path = os.path.join(ROOT, "build", "main_v58.py")
src = open(v58_path, "r", encoding="utf-8").read()

# 1. Update docstring and version header
old_docstring = '"""v58 Elite Multi-Route Precision Meta Agent — Kaggle protocol synchronized + omni-opener gate + Rank 58 Munib engine + dynamic terminal liquidation."""'
new_docstring = '"""v59 Elite Grandmaster Meta Agent — Elasticity Liquidation + Seat 1 Front-Running + Terminal Hand Flush + Low-EV Fertilizer Suppress."""'
assert old_docstring in src, "old_docstring not found in main_v58.py"
src = src.replace(old_docstring, new_docstring)

# 2. Define v59 constants and functions
v59_definitions = '''_ELASTICITY = {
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


def _suppress_low_ev_fertilizer(action, obs):
    prices = (obs.get("market") or {}).get("prices") or {}
    try:
        fert_price = float(prices.get("FERTILIZER", 100) or 100)
    except (ValueError, TypeError):
        fert_price = 100.0
    if fert_price > 1.0:
        return action

    seat = _seat(obs)
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])

    result = copy.deepcopy(action or {})
    farmer_act = list(result.get("farmer") or [])
    if farmer_act and farmer_act[0] == "COLLECT_FERTILIZER":
        f_pos = farm.get("farmer") or [4, 4]
        fx, fy = int(f_pos[0]), int(f_pos[1])
        tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
        if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
            result["farmer"] = ["HARVEST"]
        else:
            result["farmer"] = ["PASS"]

    hands_act = [list(h or ["PASS"]) for h in (result.get("hands") or [])]
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(hands_act):
        if h_act and h_act[0] == "COLLECT_FERTILIZER":
            if idx < len(hands_pos):
                hx, hy = int(hands_pos[idx][0]), int(hands_pos[idx][1])
                tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
                if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
                    hands_act[idx] = ["HARVEST"]
                else:
                    hands_act[idx] = ["PASS"]
            else:
                hands_act[idx] = ["PASS"]
    result["hands"] = hands_act
    return result


def _apply_terminal_liquidation(action, obs, step):
    if step < 715:
        return action
    result = copy.deepcopy(action or {})
    seat = _seat(obs)
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    private = obs.get("private") or {}
    shed = private.get("shed") or {}
    prices = (obs.get("market") or {}).get("prices") or {}
    inventories = private.get("inventories") or []
    shed_tiles = {(4, 4), (5, 4), (4, 5), (5, 5)}
    farmer_pos = tuple(farm.get("farmer") or [4, 4])
    farmer_inv = inventories[0] if len(inventories) > 0 else {}
    hands_pos = farm.get("hands") or []

    # 1. Terminal Hand Flush (Steps 715-719)
    farmer_holding = sum(int(v) for v in farmer_inv.values() if isinstance(v, (int, float)) and v > 0)
    if farmer_holding > 0:
        if farmer_pos in shed_tiles:
            result["farmer"] = ["DROP"]
        elif farmer_pos[0] < 4:
            result["farmer"] = ["EAST"]
        elif farmer_pos[0] > 5:
            result["farmer"] = ["WEST"]
        elif farmer_pos[1] < 4:
            result["farmer"] = ["SOUTH"]
        elif farmer_pos[1] > 5:
            result["farmer"] = ["NORTH"]

    hands_act = list(result.get("hands") or [])
    while len(hands_act) < len(hands_pos):
        hands_act.append(["PASS"])
    for h_idx, h_pos in enumerate(hands_pos):
        h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
        h_holding = sum(int(v) for v in h_inv.values() if isinstance(v, (int, float)) and v > 0)
        if h_holding > 0:
            h_pos_tuple = tuple(h_pos)
            if h_pos_tuple in shed_tiles:
                hands_act[h_idx] = ["DROP"]
            elif h_pos[0] < 4:
                hands_act[h_idx] = ["EAST"]
            elif h_pos[0] > 5:
                hands_act[h_idx] = ["WEST"]
            elif h_pos[1] < 4:
                hands_act[h_idx] = ["SOUTH"]
            elif h_pos[1] > 5:
                hands_act[h_idx] = ["NORTH"]
    result["hands"] = hands_act

    # Account for concurrent unit drops on shed tiles
    dropped = {}
    if farmer_pos in shed_tiles and farmer_holding > 0:
        for it, count in farmer_inv.items():
            if it in _SELLABLE:
                dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))
    for h_idx, h_pos in enumerate(hands_pos):
        if tuple(h_pos) in shed_tiles:
            h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
            h_holding = sum(int(v) for v in h_inv.values() if isinstance(v, (int, float)) and v > 0)
            if h_holding > 0:
                for it, count in h_inv.items():
                    if it in _SELLABLE:
                        dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))

    # 2. Liquidation: Seat 1 Front-Running at Step 715, Full Liquidation at Steps >= 716
    if step == 715:
        if seat == 1:
            cands = []
            for item in _FRAGILE_ITEMS:
                qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                if qty > 0:
                    try:
                        p = float(prices.get(item, 1) or 1)
                    except (ValueError, TypeError):
                        p = 1.0
                    score = p * _ELASTICITY.get(item, 1.0)
                    cands.append((score, item, qty))
            if cands:
                cands.sort(key=lambda x: -x[0])
                fragile_sells = [["SELL", item, qty] for _, item, qty in cands]
                existing = [
                    o for o in (action.get("market") or [])
                    if not (isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == "SELL" and o[1] in _FRAGILE_ITEMS)
                ]
                result["market"] = (fragile_sells + existing)[:10]
            else:
                result["market"] = list(action.get("market") or [])
        else:
            result["market"] = list(action.get("market") or [])
    else:  # step >= 716
        cands = []
        for item in _SELLABLE:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                score = p * _ELASTICITY.get(item, 1.0)
                cands.append((score, item, qty))
        if cands:
            cands.sort(key=lambda x: -x[0])
            result["market"] = [["SELL", item, qty] for _, item, qty in cands[:10]]
        else:
            result["market"] = list(action.get("market") or [])

    return result'''

# Replace v58 terminal liquidation with v59 enhancements
old_liquidation_block = '''def _apply_terminal_liquidation(action, obs, step):
    if step < 716:
        return action
    result = copy.deepcopy(action or {})
    shed = (obs.get("private") or {}).get("shed") or {}
    prices = (obs.get("market") or {}).get("prices") or {}
    sellable = ("STRAWBERRY", "MELON", "MILK", "WOOL", "EGG", "TOMATO", "CARROT", "WHEAT", "FERTILIZER")
    cands = []
    for item in sellable:
        qty = shed.get(item, 0)
        try:
            qty = int(qty or 0)
        except (ValueError, TypeError):
            continue
        if qty > 0:
            try:
                p = float(prices.get(item, 1) or 1)
            except (ValueError, TypeError):
                p = 1.0
            cands.append((qty * p, item, qty))
    if cands:
        cands.sort(key=lambda x: x[0], reverse=True)
        result["market"] = [["SELL", item, qty] for _, item, qty in cands[:10]]
    else:
        result["market"] = []
    return result'''

assert old_liquidation_block in src, "old_liquidation_block not found in main_v58.py"
src = src.replace(old_liquidation_block, v59_definitions)

# 3. Wrap mutoy exit path with fertilizer suppression
old_mutoy_exit = 'return _apply_terminal_liquidation(_call(_MUTOY, obs, configuration), obs, step)'
new_mutoy_exit = 'return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_call(_MUTOY, obs, configuration), obs), obs, step)'
assert old_mutoy_exit in src, "old_mutoy_exit not found"
src = src.replace(old_mutoy_exit, new_mutoy_exit)

# 4. Wrap pending early exit path with fertilizer suppression
old_early_exit = '''        if _ROUTE[seat] == "mutoy":
            return _apply_terminal_liquidation(mutoy_action, obs, step)
        if _ROUTE[seat] is None:
            return _apply_terminal_liquidation(mutoy_action, obs, step)'''

new_early_exit = '''        if _ROUTE[seat] == "mutoy":
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(mutoy_action, obs), obs, step)
        if _ROUTE[seat] is None:
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(mutoy_action, obs), obs, step)'''

assert old_early_exit in src, "old_early_exit not found"
src = src.replace(old_early_exit, new_early_exit)

# 5. Wrap bottom return with fertilizer suppression
old_bottom = 'return _apply_terminal_liquidation(action, obs, step)'
new_bottom = 'return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(action, obs), obs, step)'
assert old_bottom in src, "old_bottom not found"
src = src.replace(old_bottom, new_bottom)

# 6. Write to build/main_v59.py and build/main.py
main_v59_path = os.path.join(ROOT, "build", "main_v59.py")
main_path = os.path.join(ROOT, "build", "main.py")

with open(main_v59_path, "w", encoding="utf-8") as f:
    f.write(src)
with open(main_path, "w", encoding="utf-8") as f:
    f.write(src)

compile(src, main_v59_path, "exec")
print(f"Successfully generated {main_v59_path} and {main_path}")

# 7. Package build/submission_v59.tar.gz
tar_path = os.path.join(ROOT, "build", "submission_v59.tar.gz")
with tarfile.open(tar_path, "w:gz") as tar:
    tar.add(main_v59_path, arcname="main.py")

size = os.path.getsize(tar_path)
sha256 = hashlib.sha256(open(tar_path, "rb").read()).hexdigest()
print(f"Successfully created {tar_path} ({size:,} bytes, sha256={sha256[:16]})")
