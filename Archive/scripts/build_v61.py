"""Build v61: clean zero-loss chaser on v59 base (NO weed patch).
v61 = v59 + safe terminal-only upgrades:
1. 712-start harvest-first hand flush (covers dist<=6 by 718, HARVEST when yield+time)
2. Symmetric fragile liquidation at BOTH 714 and 715 (front-run clones in both seats)
3. TRUE dollar-impact sorting (qty*price*elasticity) for fragile + full liquidation
4. Relaxed fertilizer redirect (keep COLLECT unless low-EV/day29+yield) + Day29 purchase filter
NO weed-patch, NO step0 WEED_STATE reset, NO pre-712 behavior change.
"""
import copy
import hashlib
import os
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v59_path = os.path.join(ROOT, "build", "main_v59.py")
src = open(v59_path, "r", encoding="utf-8").read().replace("\r\n", "\n")

old_docstring = '"""v59 Elite Grandmaster Meta Agent \u2014 Elasticity Liquidation + Seat 1 Front-Running + Terminal Hand Flush + Low-EV Fertilizer Suppress."""'
new_docstring = '"""v61 Zero-Loss Chaser \u2014 712 Harvest-Flush + 714/715 Symmetric Fragile Front-Run + Dollar-Impact Liquidation + Relaxed Fertilizer Gate (no weed patch)."""'
assert old_docstring in src, "old_docstring not found in main_v59.py"
src = src.replace(old_docstring, new_docstring)

# --- 1. Helpers + relaxed fertilizer + v61 terminal block replaces v59 block ---
v59_block_start = "_ELASTICITY = {"
v59_block_end_marker = "    return result\n\n\ndef agent("
i0 = src.find(v59_block_start)
i1 = src.find(v59_block_end_marker)
assert i0 != -1 and i1 != -1, "v59 terminal block markers not found"

v61_block = '''_ELASTICITY = {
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

    seat = _seat(obs)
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
    seat = _seat(obs)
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

    if step in (714, 715):
        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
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

    return result'''

src = src[:i0] + v61_block + "\n\n\ndef agent(" + src[i1 + len(v59_block_end_marker):]

main_v61_path = os.path.join(ROOT, "build", "main_v61.py")
main_path = os.path.join(ROOT, "build", "main.py")

with open(main_v61_path, "w", encoding="utf-8") as f:
    f.write(src)
with open(main_path, "w", encoding="utf-8") as f:
    f.write(src)

compile(src, main_v61_path, "exec")
print(f"Successfully generated {main_v61_path} and {main_path}")

tar_path = os.path.join(ROOT, "build", "submission_v61.tar.gz")
with tarfile.open(tar_path, "w:gz") as tar:
    tar.add(main_v61_path, arcname="main.py")

size = os.path.getsize(tar_path)
sha256 = hashlib.sha256(open(tar_path, "rb").read()).hexdigest()
print(f"Successfully created {tar_path} ({size:,} bytes, sha256={sha256[:16]})")
