import re, os, copy, tarfile, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
boatlee_src = open(os.path.join(ROOT, "rivals", "boatlee", "boatlee_v21_decoded.py"), "r", encoding="utf-8").read()

# 1. Update docstring and version header
old_docstring = '"""V21-R1 public-state multi-route Kaggriculture agent."""'
new_docstring = '"""v58 Elite Multi-Route Precision Meta Agent — Kaggle protocol synchronized + omni-opener gate + Rank 58 Munib engine + dynamic terminal liquidation."""'
assert old_docstring in boatlee_src, "docstring not found"
src = boatlee_src.replace(old_docstring, new_docstring)

# 2. Fix step resolution & observation desynchronization (Point 3)
# Assign obs["step"] = step in the top-level wrapper before passing to submodules
old_agent_start = '''def agent(obs, configuration=None):
    step = int(obs.get("step", 0) or 0)'''

new_agent_start = '''def agent(obs, configuration=None):
    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    obs["step"] = step'''

assert old_agent_start in src, "old_agent_start not found"
src = src.replace(old_agent_start, new_agent_start)

# 3. Clean Step 1 Opener Gate (Point 1)
# Cleanly replace the full step == 1 trigger block so _MUTOY is only selected when an opponent clone/14-wheat opener is detected
# (opponent_hires >= 3 and (opponent_money <= 100 or opp_wheat >= 3 or opp_animals >= 3)), leaving _ROUTE[seat] as None otherwise.
old_step1_block = '''    if step == 1 and _ROUTE[seat] is None and opponent_hires >= 4 and opponent_money <= 20:
        if _DEFER_EARLY_MUTOY_GATE:
            _PENDING_EARLY[seat] = True
        else:
            _select(seat, "mutoy", step, {"opening_money": opponent_money})'''

new_step1_block = '''    # Omni-Opener Gate: detect any 14-wheat / Lugovoy / C95 opening regardless of cash leftover
    if step == 1 and _ROUTE[seat] is None:
        opp_farm = farms[1 - seat] if len(farms) >= 2 else {}
        opp_wheat = 0
        opp_animals = 0
        for row in opp_farm.get("tiles", []) or []:
            for t in row or []:
                if isinstance(t, dict):
                    if t.get("crop") == "WHEAT": opp_wheat += 1
                    if t.get("animal") in ("COW", "SHEEP", "GOOSE"): opp_animals += 1
        is_14_wheat_band = (opponent_hires >= 3 and opponent_money <= 20) or (opp_wheat >= 3 or opp_animals >= 3)
        if is_14_wheat_band:
            _select(seat, "mutoy", step, {"opening_money": opponent_money, "detected": "14_wheat_omni"})'''

assert old_step1_block in src, "old_step1_block not found"
src = src.replace(old_step1_block, new_step1_block)

# 4. Restore _MUNIB_FR (Rank 58) as the primary field engine (Point 2)
# In boatlee_v21_decoded.py, lines 214-216 are:
# bakery_regime = len(shops) >= 3 and shops[:3] == ("BAKERY", "BAKERY", "BAKERY")
# extra_regime = len(shops) >= 3 and shops[:3] in _EXTRA_MUNIB_SHOP_REGIMES
# route = "munib" if step < 200 or bakery_regime or extra_regime else "moon"
expected_engine = 'route = "munib" if step < 200 or bakery_regime or extra_regime else "moon"'
assert expected_engine in src, "expected_engine not found in src"

# 5. Dynamic Gross-Revenue Terminal Liquidation (Point 4)
# (steps 716-719): scan private shed and submit sell orders sorted by quantity * current_market_price.
liquidation_def = '''def _apply_terminal_liquidation(action, obs, step):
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
    return result


'''
src = src.replace("def agent(obs, configuration=None):", liquidation_def + "def agent(obs, configuration=None):")

# Wrap mutoy exit path
old_mutoy_exit = '''    if _ROUTE[seat] == "mutoy":
        _PREVIOUS_OPPONENT_MONEY[seat] = opponent_money
        return _call(_MUTOY, obs, configuration)'''

new_mutoy_exit = '''    if _ROUTE[seat] == "mutoy":
        _PREVIOUS_OPPONENT_MONEY[seat] = opponent_money
        return _apply_terminal_liquidation(_call(_MUTOY, obs, configuration), obs, step)'''

assert old_mutoy_exit in src, "old_mutoy_exit not found"
src = src.replace(old_mutoy_exit, new_mutoy_exit)

# Wrap pending early exit path
old_early_exit = '''        if _ROUTE[seat] == "mutoy":
            return mutoy_action
        if _ROUTE[seat] is None:
            return mutoy_action'''

new_early_exit = '''        if _ROUTE[seat] == "mutoy":
            return _apply_terminal_liquidation(mutoy_action, obs, step)
        if _ROUTE[seat] is None:
            return _apply_terminal_liquidation(mutoy_action, obs, step)'''

assert old_early_exit in src, "old_early_exit not found"
src = src.replace(old_early_exit, new_early_exit)

# Wrap bottom return
old_bottom = '''    if _ROUTE[seat] == "munib":
        return munib_action
    if _PENDING_SHOP_ROUTE[seat]:
        return moon_action
    if _MARKET_OVERLAY[seat]:
        return _apply_market_delta(moon_action, munib_base_action, munib_action)
    return moon_action'''

new_bottom = '''    if _ROUTE[seat] == "munib":
        action = munib_action
    elif _PENDING_SHOP_ROUTE[seat]:
        action = moon_action
    elif _MARKET_OVERLAY[seat]:
        action = _apply_market_delta(moon_action, munib_base_action, munib_action)
    else:
        action = moon_action
    return _apply_terminal_liquidation(action, obs, step)'''

assert old_bottom in src, "old_bottom not found"
src = src.replace(old_bottom, new_bottom)

# Export aliases at bottom
old_export = '''def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs, configuration)'''

new_export = '''def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs, configuration)


def kaggle_submission_agent(obs, configuration=None):
    return agent(obs, configuration)'''

assert old_export in src, "old_export not found"
src = src.replace(old_export, new_export)

# Write to build/main_v58.py and build/main.py
main_v58_path = os.path.join(ROOT, "build", "main_v58.py")
main_path = os.path.join(ROOT, "build", "main.py")

with open(main_v58_path, "w", encoding="utf-8") as f:
    f.write(src)
with open(main_path, "w", encoding="utf-8") as f:
    f.write(src)

compile(src, main_v58_path, "exec")
print(f"Successfully generated {main_v58_path} and {main_path}")

# Package build/submission_v58.tar.gz
tar_path = os.path.join(ROOT, "build", "submission_v58.tar.gz")
with tarfile.open(tar_path, "w:gz") as tar:
    tar.add(main_v58_path, arcname="main.py")

size = os.path.getsize(tar_path)
sha256 = hashlib.sha256(open(tar_path, "rb").read()).hexdigest()
print(f"Successfully created {tar_path} ({size:,} bytes, sha256={sha256[:16]})")
