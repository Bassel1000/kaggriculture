"""Build v67 Grandmaster Titan Agent.

Safe delta-build ON TOP of the exact on-disk v66 artifact:
- Takes build/main_v66.py's stan core + wrapper tail verbatim (zero transcription drift).
- Applies only two surgical deltas:
  1. Negative-EV Cow Feed Skip (384 <= step < 712, COW tiles only,
     consecutive_unfed < 1 escape guard). Helper named `_v67_tile_at` to avoid
     colliding with the stan core's own `_tile_at`.
  2. Price-gated fragile terminal pass (skip fragile items priced <= $2 on
     steps 713/714/715; dollar-impact backfill on all three steps).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v66.py")

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

MARK66 = "# v66 Grandmaster Wrapper Stack"
assert MARK66 in src, "v66 wrapper marker not found"
head, tail = src.split(MARK66, 1)
tail = MARK66.replace("v66", "v67") + tail

# --- Delta 1a: constants + helpers (insert before _suppress_low_ev_fertilizer) ---
anchor = "def _suppress_low_ev_fertilizer(action, obs):"
assert anchor in tail, "fertilizer anchor not found"
helpers = '''_FRAGILE_MIN_PRICE = 2.0
_FEED_SKIP_START = 384
_FEED_SKIP_END = 712


def _v67_tile_at(tiles, pos):
    try:
        x, y = int(pos[0]), int(pos[1])
    except (ValueError, TypeError, IndexError):
        return None
    if 0 <= y < len(tiles) and 0 <= x < len(tiles[y]):
        tile = tiles[y][x]
        return tile if isinstance(tile, dict) else None
    return None


def _skip_neg_ev_cow_feed(action, obs, step, milk_px, wheat_px):
    """Skip negative-EV cow feeding on deep-glut boards (escape-proof).

    1 wheat/day/cow -> ~1.1 milk/day. When milk is crashed ($1) and wheat is at
    ceiling ($40-50), each feeding burns ~$45 of wheat for ~$1 of milk. Skipping
    every other day halves that burn. The consecutive_unfed < 1 guard guarantees
    animals are never unfed twice in a row (2 consecutive unfed days = escape).
    Sheep are never gated (wool is premium on exactly these boards).
    """
    if not (_FEED_SKIP_START <= step < _FEED_SKIP_END):
        return action
    is_mid_glut = (step < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (step >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if not (is_mid_glut or is_late_neg_ev):
        return action

    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])
    if not tiles:
        return action

    def gate(act_list, pos):
        if not act_list or act_list[0] != "FEED":
            return act_list
        tile = _v67_tile_at(tiles, pos)
        if tile is None or tile.get("animal") != "COW":
            return act_list
        try:
            unfed = int(tile.get("consecutive_unfed", 0) or 0)
        except (ValueError, TypeError):
            unfed = 0
        if unfed >= 1:
            return act_list
        return ["PASS"]

    result = copy.deepcopy(action or {})
    f_pos = farm.get("farmer") or [4, 4]
    result["farmer"] = gate(list(result.get("farmer") or ["PASS"]), f_pos)

    hands_act = [list(h or ["PASS"]) for h in (result.get("hands") or [])]
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(hands_act):
        if idx < len(hands_pos):
            hands_act[idx] = gate(h_act, hands_pos[idx])
    result["hands"] = hands_act
    return result


'''
tail = tail.replace(anchor, helpers + anchor, 1)

# --- Delta 2a: price-gate fragile candidates (713/714/715) ---
old_frag = """        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))"""
assert old_frag in tail, "fragile block not found"
new_frag = """        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                if p <= _FRAGILE_MIN_PRICE:
                    continue
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))"""
tail = tail.replace(old_frag, new_frag, 1)

# --- Delta 2b: backfill on all three fragile steps (was step-715-only) ---
old_bf = "        if step == 715 and len(fragile_sells) < 10:"
assert old_bf in tail, "backfill gate not found"
tail = tail.replace(old_bf, "        if len(fragile_sells) < 10:", 1)

# --- Delta 2c: also skip crashed fragile items leaking via backfill loop ---
old_bf2 = """            for item in _SELLABLE:
                if item not in fragile_items_sold:
                    qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                    if qty > 0:
                        try:
                            p = float(prices.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        other_cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))"""
assert old_bf2 in tail, "backfill loop not found"
new_bf2 = """            for item in _SELLABLE:
                if item not in fragile_items_sold:
                    qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                    if qty > 0:
                        try:
                            p = float(prices.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        if p <= _FRAGILE_MIN_PRICE and item in _FRAGILE_ITEMS:
                            continue
                        other_cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))"""
tail = tail.replace(old_bf2, new_bf2, 1)

# --- Delta 1b: wire feed-skip into agent() tail ---
old_tail = "    return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(act, obs), obs, step)"
assert old_tail in tail, "agent tail not found"
new_tail = ("    act = _suppress_low_ev_fertilizer(act, obs)\n"
            "    act = _skip_neg_ev_cow_feed(act, obs, step, milk_px, wheat_px)\n"
            "    return _apply_terminal_liquidation(act, obs, step)")
tail = tail.replace(old_tail, new_tail, 1)

# --- Docstring bump (line 0 only) ---
v67_src = head + tail
if v67_src.startswith('"""v66'):
    eol = v67_src.find("\n")
    v67_src = '"""v67 Grandmaster Titan - Neg-EV Cow Feed Skip + Price-Gated Terminal + Starvation-Proof Feed Gate + Clone-Gated Surge' + v67_src[eol:]

out_v67 = os.path.join(ROOT, "build", "main_v67.py")
out_main = os.path.join(ROOT, "build", "main.py")
with open(out_v67, "w", encoding="utf-8", newline="") as f:
    f.write(v67_src)
with open(out_main, "w", encoding="utf-8", newline="") as f:
    f.write(v67_src)

compile(v67_src, out_v67, "exec")
print(f"Generated {out_v67} ({os.path.getsize(out_v67):,} bytes)")

# --- Self-check: no wrapper name may shadow a stan-core global ---
import re
stan_globals = set(re.findall(r"^(?:def|_?[A-Z][A-Z0-9_]*)\s*(?:=\s*|def\s+(\w+))", head, re.M))
stan_names = set(re.findall(r"^def (\w+)", head, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", head, re.M))
wrap_names = set(re.findall(r"^def (\w+)", tail, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", tail, re.M))
collision = (stan_names & wrap_names) - {"copy", "json"}
print("stan/wrapper name collisions:", collision or "NONE")
assert not collision, f"Name collision would clobber stan core: {collision}"
print("Collision check PASSED")
