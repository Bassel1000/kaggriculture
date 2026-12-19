"""Build v78 price-adaptive portfolio & staged front-running agent.

Delta ON TOP of build/main_v77.py (tapes byte-preserved; additive code only):

1. Price-Adaptive Continuation Router at Step 144 (`_V78_PRICE_ROUTER_ON`):
   - v77 ran Plan 0 (8C/6S/3G) on 77% of boards where YARN_STORE was not in town,
     losing -$20k to -$35k on sustained wool booms ($220-$240 wool vs $1 milk).
   - Tapes 9 (6C/11S) and 12 (4C/14S) already share the exact 0-144 step prefix.
   - At step 144, if no specific yarn shop plan matched:
     - If wool_px >= 200.0 and milk_px <= 40.0 -> route to Tape 12 (4C/14S).
     - If wool_px >= 160.0 and milk_px <= 75.0 -> route to Tape 9 (6C/11S).
     - Otherwise -> route to Plan 0 (8C/6S/3G).
   - 100% deterministic in self-play (mirror-safe, exact $0 ties).

2. Staged Pre-Terminal Front-Running (`_v78_staged_liquidate`):
   - Ep 111273237 proved an identical 8C/6S/3G herd beat v77 by +$29k by
     front-running Tomato, Strawberry, Milk and Wool on steps 672, 695, 696, 707, 712.
   - Clone-gated to ensure 100% exact $0 mirror ties.
   - Sells fragile goods (STRAWBERRY, TOMATO, WOOL, MILK, MELON) in open slots.

3. Refine `_V77_SHED_PRESSURE`:
   - Raise from 55 to 75 so it functions as a true shed overflow valve.

Also packages build/submission_v78.tar.gz (main.py arcname) + smoke tests.
"""
import importlib.util
import os
import tarfile
import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v77.py")
OUT = os.path.join(ROOT, "build", "main_v78.py")
TAR = os.path.join(ROOT, "build", "submission_v78.tar.gz")

V78_ROUTER_VARS = '''
_V78_PRICE_ROUTER_ON = True  # v78 price-adaptive tape routing at step 144
_V78_WOOL_SUPER_PX = 200.0   # route to Tape 12 (4C/14S)
_V78_MILK_SUPER_MAX = 40.0
_V78_WOOL_HIGH_PX = 160.0    # route to Tape 9 (6C/11S)
_V78_MILK_HIGH_MAX = 75.0

_V78_STAGED_LIQUIDATE_ON = True
_V78_LIQUIDATE_STEPS = (672, 695, 696, 707, 712)
_V78_FRAGILE_ITEMS = ("STRAWBERRY", "TOMATO", "WOOL", "MILK", "MELON")


def _v78_staged_liquidate(action, shed, obs, exec_turn):
    """v78: Clone-gated staged liquidation of high-value goods on steps 672, 695, 696, 707, 712.
    
    Son Pham (Ep 111273237) proved +$29k EV over v77 with identical 8C/6S/3G herd by
    front-running Tomato, Strawberry, Milk and Wool ahead of the universal step 715 market flood.
    Clone-gated to preserve 100% exact $0 mirror tie equity."""
    if not _V78_STAGED_LIQUIDATE_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t not in _V78_LIQUIDATE_STEPS:
        return action
    
    try:
        seat = int(_get(obs, "player", 0) or 0)
        farms = list(_get(obs, "farms", []) or [])
        my_farm = farms[seat] if seat < len(farms) else {}
        opp_farm = farms[1 - seat] if (1 - seat) < len(farms) else {}
        is_clone = (
            abs(float(opp_farm.get("money", 0) or 0) - float(my_farm.get("money", 0) or 0)) < 1.0
            and len(opp_farm.get("hands", []) or []) == len(my_farm.get("hands", []) or [])
        )
        if is_clone:
            return action
    except Exception:
        pass

    try:
        shed_d = shed or {}
        mkt = list(action.get("market") or [])
        slots_left = 10 - len(mkt)
        if slots_left <= 0:
            return action
        
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        
        for item in _V78_FRAGILE_ITEMS:
            if slots_left <= 0:
                break
            stock = max(0, int(_get(shed_d, item, 0) or 0))
            px = float(prices.get(item, 0) if isinstance(prices, dict) else 0)
            if stock >= 2 and px >= 10.0:
                qty = min(stock, 8) if t < 712 else stock
                existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL" and o[1] == item), None)
                if existing is not None:
                    existing[2] = max(int(existing[2]), qty)
                else:
                    mkt.append(["SELL", item, int(qty)])
                    slots_left -= 1
        action["market"] = mkt
    except Exception:
        pass
    return action
'''

ROUTER_ANCHOR = '''        if "tape_locked" not in st and int(st["exec_turn"]) >= _SWITCH_STEP:
            try:
                _shops = tuple(list((_get(obs, "town", {}) or {}).get("unlocked_shops", []) or [])[:2])
            except (AttributeError, TypeError):
                _shops = ()
            st["_tape_idx"] = int(_SHOP_PLANS.get(_shops, 0) or 0)
            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True'''

ROUTER_REPLACEMENT = '''        if "tape_locked" not in st and int(st["exec_turn"]) >= _SWITCH_STEP:
            try:
                _shops = tuple(list((_get(obs, "town", {}) or {}).get("unlocked_shops", []) or [])[:2])
            except (AttributeError, TypeError):
                _shops = ()
            shop_choice = int(_SHOP_PLANS.get(_shops, 0) or 0)
            if shop_choice != 0:
                st["_tape_idx"] = shop_choice
            elif _V78_PRICE_ROUTER_ON:
                try:
                    px_dict = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
                    wool_px = float(px_dict.get("WOOL", 0) if isinstance(px_dict, dict) else 0)
                    milk_px = float(px_dict.get("MILK", 0) if isinstance(px_dict, dict) else 0)
                except (TypeError, ValueError, AttributeError):
                    wool_px, milk_px = 0.0, 0.0
                if wool_px >= _V78_WOOL_SUPER_PX and milk_px <= _V78_MILK_SUPER_MAX:
                    st["_tape_idx"] = 12  # 4C / 14S ultra-sheep
                elif wool_px >= _V78_WOOL_HIGH_PX and milk_px <= _V78_MILK_HIGH_MAX:
                    st["_tape_idx"] = 9   # 6C / 11S sheep-heavy
                else:
                    st["_tape_idx"] = 0
            else:
                st["_tape_idx"] = 0
            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True'''

CALL_ANCHOR = '''        if _V77_WOOLDUMP_ON:
            action = _v77_wool_dump(action, shed_now2, obs, st["exec_turn"])'''

CALL_REPLACEMENT = '''        if _V77_WOOLDUMP_ON:
            action = _v77_wool_dump(action, shed_now2, obs, st["exec_turn"])
        if _V78_STAGED_LIQUIDATE_ON:
            action = _v78_staged_liquidate(action, shed_now2, obs, st["exec_turn"])'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

# Verify anchors
assert src.count(ROUTER_ANCHOR) == 1, "ROUTER_ANCHOR not found exactly once"
assert src.count(CALL_ANCHOR) == 1, "CALL_ANCHOR not found exactly once"

# Name collision assertions
for name in ("_V78_PRICE_ROUTER_ON", "_v78_staged_liquidate",
             "_V78_WOOL_SUPER_PX", "_V78_MILK_SUPER_MAX",
             "_V78_WOOL_HIGH_PX", "_V78_MILK_HIGH_MAX",
             "_V78_STAGED_LIQUIDATE_ON", "_V78_LIQUIDATE_STEPS"):
    assert src.count(name) == 0, name

# Also tune _V77_SHED_PRESSURE from 55 to 75
assert "_V77_SHED_PRESSURE = 55" in src
out = src.replace("_V77_SHED_PRESSURE = 55", "_V77_SHED_PRESSURE = 75", 1)

# Insert v78 router vars and function before `def _v77_wool_dump`
out = out.replace("def _v77_wool_dump(action, shed, obs, exec_turn):",
                  V78_ROUTER_VARS.strip("\n") + "\n\n\n" + "def _v77_wool_dump(action, shed, obs, exec_turn):", 1)

# Insert router replacement in agent()
out = out.replace(ROUTER_ANCHOR, ROUTER_REPLACEMENT, 1)

# Insert staged liquidate call in agent()
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)

# Update docstring
end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v78 price-adaptive portfolio & staged front-running on v77 stack"""'
       + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print(f"Generated {OUT} ({os.path.getsize(OUT):,} bytes)")

def get_blob(text, var):
    marker = '_%s = "' % var
    i = text.find(marker)
    j = text.find('"', i + len(marker))
    return text[i + len(marker):j]

for var in ("ROUTE_B85", "TAPES_B85"):
    assert get_blob(src, var) == get_blob(out, var), var
print("Blobs identical to v77: OK")

print("Verifying v78 entrypoints...")
spec = importlib.util.spec_from_file_location("v78_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V78_PRICE_ROUTER_ON is True
assert mod._V78_STAGED_LIQUIDATE_ON is True
assert callable(mod._v78_staged_liquidate)

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

# 2-arg entrypoint verification
o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None
print("Smoke test passed (1-arg and 2-arg entrypoints verified).")

print(f"Packaging {TAR}...")
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print(f"OK {TAR} ({os.path.getsize(TAR):,} bytes)")
