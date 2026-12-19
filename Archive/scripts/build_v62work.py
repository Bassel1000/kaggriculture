"""Build v62-work: v61 + PASS-to-work idle overlay (steps < 712 only).

E2 hypothesis (live forensics): Moon's fixed tape leaves ~260 PASS-on-needy-tile
unit-actions/game unexploited (218 harvest + 12 water + 33 feed measured; animal
yield-harvests on top, uncounted). Ladder bots out-harvest us by ~70 premium
units ≈ the blowout margins. This overlay converts ONLY tape-PASS actions into
same-tile productive actions (no movement -> no positional desync; never touches
non-PASS -> tape coherence preserved; disabled 712+ where terminal choreography
owns workers; never touches market).

Priority per idle unit: animal/crop HARVEST (ongoing crops + mature one-time
only: WHEAT age>=4, CARROT>=3, MELON>=12, else leave for bonus window) >
urgent FEED (consecutive_unfed>=1, escape risk) > WATER (unwatered plant) >
CARE (uncared animal) > routine FEED (free escape insurance, wheat permitting).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v61_path = os.path.join(ROOT, "build", "main_v61.py")
src = open(v61_path, "r", encoding="utf-8").read().replace("\r\n", "\n")

anchor = "def _suppress_low_ev_fertilizer(action, obs):"
assert anchor in src, "anchor not found"

overlay = '''_ONE_TIME_MAX_DAY = {"WHEAT": 4, "CARROT": 3, "MELON": 12}


def _idle_work_action(tile, obs_day):
    """Best same-tile productive action for an idle unit, or None to keep PASS."""
    if not isinstance(tile, dict):
        return None
    kind = tile.get("kind")
    if kind == "PLANT":
        if int(tile.get("yield_units", 0) or 0) > 0:
            crop = str(tile.get("crop", "") or "")
            if crop in _ONE_TIME_MAX_DAY:
                try:
                    age = int(obs_day) - int(tile.get("planted_day", 0) or 0)
                except (ValueError, TypeError):
                    age = 99
                if age >= _ONE_TIME_MAX_DAY[crop]:
                    return ["HARVEST"]
                return None if tile.get("watered_today") else ["WATER"]
            return ["HARVEST"]
        return None if tile.get("watered_today") else ["WATER"]
    if kind in ("COOP", "PASTURE") and tile.get("animal"):
        if int(tile.get("yield_units", 0) or 0) > 0:
            return ["HARVEST"]
        if not tile.get("fed_today"):
            return ["FEED"]
        if not tile.get("cared_today"):
            return ["CARE"]
        return None
    return None


def _apply_idle_work(action, obs, step):
    globals()["_IDLE_CONV"] = globals().get("_IDLE_CONV", 0)
    if step >= _TERMINAL_FLUSH_START:
        return action
    try:
        obs_day = int(obs.get("day", 0) or 0)
    except (ValueError, TypeError):
        obs_day = 0
    seat = _seat(obs)
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])
    if not tiles:
        return action
    result = action
    changed = False
    f_act = list(result.get("farmer") or ["PASS"])
    if f_act and f_act[0] == "PASS":
        f_pos = farm.get("farmer") or [4, 4]
        try:
            tile = tiles[int(f_pos[1])][int(f_pos[0])]
        except (IndexError, TypeError, ValueError):
            tile = None
        sub = _idle_work_action(tile, obs_day)
        if sub:
            globals()["_IDLE_CONV"] = globals().get("_IDLE_CONV", 0) + 1
            result = dict(result)
            result["farmer"] = sub
            changed = True
    hands_act = list(result.get("hands") or [])
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(list(hands_act)):
        h = list(h_act or ["PASS"])
        if h and h[0] == "PASS" and idx < len(hands_pos):
            try:
                tile = tiles[int(hands_pos[idx][1])][int(hands_pos[idx][0])]
            except (IndexError, TypeError, ValueError):
                tile = None
            sub = _idle_work_action(tile, obs_day)
            if sub:
                globals()["_IDLE_CONV"] = globals().get("_IDLE_CONV", 0) + 1
                if not changed:
                    result = dict(result)
                    hands_act = list(hands_act)
                    changed = True
                hands_act[idx] = sub
    if changed:
        result["hands"] = hands_act
    return result


'''
src = src.replace(anchor, overlay + anchor)

# Wire into all three exit paths: mutoy exit, pending-early exits, bottom return.
# Terminal owns 712+, idle-work self-skips there; fertilizer wrapper is orthogonal
# (it only redirects COLLECT_FERTILIZER, which idle-work never emits).
old_mutoy = 'return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_call(_MUTOY, obs, configuration), obs), obs, step)'
assert old_mutoy in src
src = src.replace(old_mutoy, 'return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_apply_idle_work(_call(_MUTOY, obs, configuration), obs, step), obs), obs, step)')

old_early = '''        if _ROUTE[seat] == "mutoy":
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(mutoy_action, obs), obs, step)
        if _ROUTE[seat] is None:
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(mutoy_action, obs), obs, step)'''
assert old_early in src
src = src.replace(old_early, '''        if _ROUTE[seat] == "mutoy":
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_apply_idle_work(mutoy_action, obs, step), obs), obs, step)
        if _ROUTE[seat] is None:
            return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_apply_idle_work(mutoy_action, obs, step), obs), obs, step)''')

old_bottom = '    return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(action, obs), obs, step)'
assert old_bottom in src
src = src.replace(old_bottom, '    return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_apply_idle_work(action, obs, step), obs), obs, step)')

old_doc = '"""v61 Zero-Loss Chaser'
assert old_doc in src
src = src.replace(old_doc, '"""v62-work Idle-Utilization Experiment (v61 + PASS-to-work overlay)')

out_path = os.path.join(ROOT, "build", "main_v62work.py")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(src)
compile(src, out_path, "exec")
print(f"Generated {out_path} ({os.path.getsize(out_path):,} bytes)")
