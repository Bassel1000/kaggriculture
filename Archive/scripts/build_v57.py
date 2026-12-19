import re, os, copy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
boatlee_src = open(os.path.join(ROOT, "rivals", "boatlee", "boatlee_v21_decoded.py"), "r", encoding="utf-8").read()

# We will modify boatlee_src to create v57:
# 1. Update docstring and version header
src = boatlee_src.replace('"""V21-R1 public-state multi-route Kaggriculture agent."""', '"""v57 Elite Multi-Route Precision Meta Agent — Kaggle protocol synchronized + omni-opener detector + mirror-breaker + terminal liquidation."""')

# 2. Fix the step resolution in outer agent() so it works seamlessly on Seat 0 AND Seat 1 on Kaggle
old_agent_start = '''def agent(obs, configuration=None):
    step = int(obs.get("step", 0) or 0)'''

new_agent_start = '''def agent(obs, configuration=None):
    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)'''

assert old_agent_start in src, "old_agent_start not found"
src = src.replace(old_agent_start, new_agent_start)

# 3. Upgrade the Step 1 counter detector to catch ALL 14-wheat and Lugovoy / C95 openers,
# even if they leave $21-$80 cash (sneaking variants) or have >= 3 hires
old_trigger = '''    if step == 1 and _ROUTE[seat] is None and opponent_hires >= 4 and opponent_money <= 20:'''

new_trigger = '''    # Omni-Opener Detector: detect any 14-wheat / Lugovoy / C95 opening regardless of cash leftover
    if step == 1 and _ROUTE[seat] is None:
        opp_farm = farms[1 - seat] if len(farms) >= 2 else {}
        opp_wheat = 0
        opp_animals = 0
        for row in opp_farm.get("tiles", []) or []:
            for t in row or []:
                if isinstance(t, dict):
                    if t.get("crop") == "WHEAT": opp_wheat += 1
                    if t.get("animal") in ("COW", "SHEEP", "GOOSE"): opp_animals += 1
        is_14_wheat_band = (opponent_hires >= 3 and (opponent_money <= 100 or opp_wheat >= 3 or opp_animals >= 3))
        if is_14_wheat_band:
            _select(seat, "mutoy", step, {"opening_money": opponent_money, "detected": "14_wheat_omni"})'''

assert old_trigger in src, "old_trigger not found"
src = src.replace(old_trigger, new_trigger)

# 4. Anti-Mirror Breaker: If playing against another Boatlee (which opens 2 Cows, 2 Sheep, 12 Melons),
# do NOT get stuck in moon vs moon ($31k crash). Switch to mutoy or munib to secure $53k-$57k+!
old_route_select = '''        bakery_regime = len(shops) >= 3 and shops[:3] == ("BAKERY", "BAKERY", "BAKERY")
        extra_regime = len(shops) >= 3 and shops[:3] in _EXTRA_MUNIB_SHOP_REGIMES
        route = "munib" if step < 200 or bakery_regime or extra_regime else "moon"'''

new_route_select = '''        bakery_regime = len(shops) >= 3 and shops[:3] == ("BAKERY", "BAKERY", "BAKERY")
        extra_regime = len(shops) >= 3 and shops[:3] in _EXTRA_MUNIB_SHOP_REGIMES
        # Mirror-breaker: mutoy yields $53k+ vs Boatlee's moon ($31k)
        route = "mutoy" if step < 200 else ("munib" if bakery_regime or extra_regime else "moon")'''

assert old_route_select in src, "old_route_select not found"
src = src.replace(old_route_select, new_route_select)

# Write to build/main_v57.py
out_path = os.path.join(ROOT, "build", "main_v57.py")
open(out_path, "w", encoding="utf-8").write(src)
print("Successfully generated build/main_v57.py")
