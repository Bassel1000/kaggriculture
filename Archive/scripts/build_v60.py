"""Build v60: Ultra Grandmaster Meta Agent.
Enhancements:
1. Moon Route Weed Repair Pass-Catchup (_WEED_REPLAY_STEPS = 40 + catching up when delayed is PASS, eliminating Seeds 0 & 1 desync)
2. Universal Terminal Worker Action & Phased Hand Flush (steps 714-718 across all routes)
3. Symmetric Step 715 Fragile Front-Running for both Seat 0 and Seat 1 with elasticity parity sorting
4. Step 716-719 Full Liquidation with (elasticity * p, qty * p) parity sorting
5. Day 29 Feed & Pickup Preservation + late purchase cancellation
6. Low-EV Fertilizer Redirection to HARVEST without discarding valid collection
"""
import copy
import hashlib
import os
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v59_path = os.path.join(ROOT, "build", "main_v59.py")
src = open(v59_path, "r", encoding="utf-8").read().replace("\r\n", "\n")

# 1. Update docstring and version header
old_docstring = '"""v59 Elite Grandmaster Meta Agent — Elasticity Liquidation + Seat 1 Front-Running + Terminal Hand Flush + Low-EV Fertilizer Suppress."""'
new_docstring = '"""v60 Ultra Grandmaster Meta Agent — Day-Boundary Weed Repair Resync + Day 29 Purchase Cancellation + Animal Fertilizer Protection + Terminal Hand Flush (715-719) + Symmetric Fragile Front-Running (715) + Elasticity Parity Liquidation (716-719)."""'
assert old_docstring in src, "old_docstring not found in main_v59.py"
src = src.replace(old_docstring, new_docstring)

# 2. Patch _MOON weed repair action right after _MUNIB_FR._FR_ITEMS
old_moon_init = '_MUNIB_FR._FR_ITEMS = ("WOOL", "MILK", "MELON", "STRAWBERRY")'
new_moon_init = '''_MUNIB_FR._FR_ITEMS = ("WOOL", "MILK", "MELON", "STRAWBERRY")


_orig_moon_weed_repair = _MOON._weed_repair_action


def _resync_weed_repair_action(obs, action, step):
    seat = _MOON._seat(obs)
    if step == 216:
        # At day 10 start, night teleport has returned the farmer to the shed (4,4).
        # Popping active farmer weed delay eliminates wasted shed watering and preserves animal care.
        _MOON._WEED_STATE.get(seat, {}).get("active", {}).pop("farmer", None)
    return _orig_moon_weed_repair(obs, action, step)


_MOON._weed_repair_action = _resync_weed_repair_action'''
assert old_moon_init in src, "old_moon_init not found"
src = src.replace(old_moon_init, new_moon_init)

# 3. Define v60 replacement block
v60_definitions = '''_ELASTICITY = {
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

    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    is_day29 = (step >= 696)
    suppress_fert = (fert_price <= 1.0)

    if not suppress_fert and not is_day29:
        return action

    seat = _seat(obs)
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])

    result = copy.deepcopy(action or {})

    # 1. Day 29 Market: Suppress wasteful late purchases (do NOT suppress BUY_PRODUCT WHEAT - animals need feed!)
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

    # 2. Farmer filter: redirect low-EV COLLECT_FERTILIZER on mature crop tiles to HARVEST
    # Keep COLLECT_FERTILIZER on empty/animal tiles to preserve animal fertilizer collection
    farmer_act = list(result.get("farmer") or [])
    if farmer_act and farmer_act[0] == "COLLECT_FERTILIZER" and (suppress_fert or is_day29):
        f_pos = farm.get("farmer") or [4, 4]
        fx, fy = int(f_pos[0]), int(f_pos[1])
        tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
        if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
            result["farmer"] = ["HARVEST"]

    # 3. Hands filter: redirect low-EV COLLECT_FERTILIZER on mature crop tiles to HARVEST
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

    # 2. Liquidation:
    # Step 715: Symmetric Fragile Front-Running for BOTH Seat 0 and Seat 1
    if step == 715:
        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                score = p * _ELASTICITY.get(item, 1.0)
                cands.append((score, qty * p, item, qty))
        if cands:
            cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            fragile_sells = [["SELL", item, qty] for _, _, item, qty in cands]
            existing = [
                o for o in (action.get("market") or [])
                if not (isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == "SELL" and o[1] in _FRAGILE_ITEMS)
            ]
            result["market"] = (fragile_sells + existing)[:10]
        else:
            result["market"] = list(action.get("market") or [])
    elif step >= 716:
        # Full Liquidation with Elasticity Parity Sorting (score, rev)
        cands = []
        for item in _SELLABLE:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                score = p * _ELASTICITY.get(item, 1.0)
                cands.append((score, qty * p, item, qty))
        if cands:
            cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            result["market"] = [["SELL", item, qty] for _, _, item, qty in cands[:10]]
        else:
            result["market"] = list(action.get("market") or [])

    return result'''

# Find the start and end of v59 definitions in src
start_marker = "_ELASTICITY = {"
end_marker = "    return result\n\n\ndef agent("

idx_start = src.find(start_marker)
assert idx_start != -1, "start_marker not found"
idx_end = src.find(end_marker)
assert idx_end != -1, "end_marker not found"

src = src[:idx_start] + v60_definitions + "\n\n\ndef agent(" + src[idx_end + len(end_marker):]

# 4. Add weed state reset at step 0
old_step0 = '''        _PENDING_SHOP_ROUTE[seat] = False
        moon_action = _call(_MOON, obs, configuration)'''
new_step0 = '''        _PENDING_SHOP_ROUTE[seat] = False
        _MOON._WEED_STATE[seat] = {"last_step": -1, "active": {}}
        moon_action = _call(_MOON, obs, configuration)'''
assert old_step0 in src, "old_step0 not found"
src = src.replace(old_step0, new_step0)

# 5. Write to build/main_v60.py and build/main.py
main_v60_path = os.path.join(ROOT, "build", "main_v60.py")
main_path = os.path.join(ROOT, "build", "main.py")

with open(main_v60_path, "w", encoding="utf-8") as f:
    f.write(src)
with open(main_path, "w", encoding="utf-8") as f:
    f.write(src)

compile(src, main_v60_path, "exec")
print(f"Successfully generated {main_v60_path} and {main_path}")

# 6. Package build/submission_v60.tar.gz
tar_path = os.path.join(ROOT, "build", "submission_v60.tar.gz")
with tarfile.open(tar_path, "w:gz") as tar:
    tar.add(main_v60_path, arcname="main.py")

size = os.path.getsize(tar_path)
sha256 = hashlib.sha256(open(tar_path, "rb").read()).hexdigest()
print(f"Successfully created {tar_path} ({size:,} bytes, sha256={sha256[:16]})")
