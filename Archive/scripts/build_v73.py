"""Build v73 portfolio (shop-routed tape switch) on the exact v72 artifact.

Delta ON TOP of build/main_v72shop0.py (byte-preserved except splices):
- Embeds yhay81 shop-router continuations (plans 2-12; plan 0 already the
  base tape; plan 1 EXCLUDED -- its field diverges at step 70, so a
  step-144 switch would desync positions; its pair (YARN,FARMERS) remaps
  to plan 9, same 6C/11S sheep family).
- Selector: at exec_turn >= 144 (both seats see the same first-2 shops),
  latch st[_tape] per SHOP_PLANS (default 0), never switch back.
  Mirror-safe: shops are shared, so both seats latch identically.
- All schedule reads route through the latched tape: main copy, weed
  repair trace, front-run next-emission. Server warm-up fold keeps the
  shared opening (identical bytes in all tapes 0-143).

Blast radius: yarn-board games only (~23% have yarn in first 2); plan-0
boards are byte-identical to v72.
"""
import base64
import copy
import json
import os
import re
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v72shop0.py")
OUT = os.path.join(ROOT, "build", "main_v73.py")

IDX = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

plans = json.load(open(os.path.join(ROOT, "actions.json")))
tapes = {}
for k in IDX:
    t = plans[k]
    assert len(t) == 719, k
    t = t + [json.loads(json.dumps(t[-1]))]  # pad to 720 like v72
    tapes[str(k)] = t
raw = json.dumps(tapes, separators=(",", ":")).encode("utf-8")
blob = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
print(f"payload: {len(tapes)} tapes, b85 {len(blob):,} chars")

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

# --- Splice 1: multi-tape payload + selector table after _ACTIONS decode ---
anchor = '_ACTIONS = json.loads(zlib.decompress(base64.b85decode(_ROUTE_B85)).decode("utf-8"))'
assert anchor in src
helpers = anchor + '''


_TAPES_B85 = "%s"
_TAPES = {int(k): v for k, v in json.loads(zlib.decompress(base64.b85decode(_TAPES_B85)).decode("utf-8")).items()}
_SWITCH_STEP = 144
# yhay81 SHOP_PLANS (first-2-shops -> plan), except (YARN_STORE,
# FARMERS_MARKET) remapped 1 -> 9: plan 1's field diverges at step 70, so a
# step-144 switch onto it would desync positions; plan 9 is the same
# yarn-first 6C/11S sheep family with the shared opening.
_SHOP_PLANS = {
    ("BAKERY", "YARN_STORE"): 3,
    ("BRUNCH_SPOT", "YARN_STORE"): 4,
    ("FARMERS_MARKET", "YARN_STORE"): 5,
    ("ICE_CREAM_SHOP", "YARN_STORE"): 6,
    ("PET_CAFE", "YARN_STORE"): 5,
    ("PIZZA_SHOP", "YARN_STORE"): 7,
    ("SMOOTHIE_SHOP", "YARN_STORE"): 8,
    ("YARN_STORE", "BAKERY"): 9,
    ("YARN_STORE", "BRUNCH_SPOT"): 9,
    ("YARN_STORE", "FARMERS_MARKET"): 9,
    ("YARN_STORE", "ICE_CREAM_SHOP"): 9,
    ("YARN_STORE", "PET_CAFE"): 10,
    ("YARN_STORE", "PIZZA_SHOP"): 6,
    ("YARN_STORE", "SMOOTHIE_SHOP"): 11,
    ("YARN_STORE", "YARN_STORE"): 12,
}


def _selected_tape(st):
    return st.get("_tape") or _ACTIONS''' % blob
src = src.replace(anchor, helpers, 1)

# --- Splice 2: weed-repair trace reads the latched tape ---
old_trace = '''def _trace_unit_action(step, actor_index):
    """Scheduled op for a unit at `step`; actor_index -1 = farmer, >=0 = hand."""
    idx = max(0, min(int(step), len(_ACTIONS) - 1))
    trace = _ACTIONS[idx] or {}'''
new_trace = '''def _trace_unit_action(step, actor_index, tape=None):
    """Scheduled op for a unit at `step`; actor_index -1 = farmer, >=0 = hand."""
    base = tape if isinstance(tape, list) else _ACTIONS
    idx = max(0, min(int(step), len(base) - 1))
    trace = base[idx] or {}'''
assert old_trace in src
src = src.replace(old_trace, new_trace, 1)

old_repair = '''            # Replay the trace from the turn AFTER this repair started.
            base = repairs[ai].get("sched_idx", 0) + (0 if server_mode else 0)
            acts[ai] = _trace_unit_action(base + age - 1, ai - 1)'''
new_repair = '''            # Replay the trace from the turn AFTER this repair started.
            base = repairs[ai].get("sched_idx", 0) + (0 if server_mode else 0)
            try:
                _tape = (_SEATS.get(seat) or {}).get("_tape") or _ACTIONS
            except (AttributeError, TypeError):
                _tape = _ACTIONS
            acts[ai] = _trace_unit_action(base + age - 1, ai - 1, _tape)'''
assert old_repair in src
src = src.replace(old_repair, new_repair, 1)

# --- Splice 3: selector + tape-routed reads in agent() ---
# Tape must exist BEFORE the idx computation (which runs before exec_turn).
old_pre = '''        if 0 <= int(st.get("due_step", -1)) < step and st["due_step"] != step:
            st["due_step"], st["due"] = -1, {}

        # Schedule index of THIS emission.'''
new_pre = '''        if 0 <= int(st.get("due_step", -1)) < step and st["due_step"] != step:
            st["due_step"], st["due"] = -1, {}
        if "_tape" not in st:
            st["_tape"] = _ACTIONS
            st["_tape_idx"] = 0
        _AT = _selected_tape(st)

        # Schedule index of THIS emission.'''
assert old_pre in src
src = src.replace(old_pre, new_pre, 1)

old_exec = '''        st["exec_turn"] = step + 1 if server_mode else step

        farm = _farm(obs, seat)'''
new_exec = '''        st["exec_turn"] = step + 1 if server_mode else step
        if "tape_locked" not in st and int(st["exec_turn"]) >= _SWITCH_STEP:
            try:
                _shops = tuple(list((_get(obs, "town", {}) or {}).get("unlocked_shops", []) or [])[:2])
            except (AttributeError, TypeError):
                _shops = ()
            st["_tape_idx"] = int(_SHOP_PLANS.get(_shops, 0) or 0)
            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True
        _AT = _selected_tape(st)

        farm = _farm(obs, seat)'''
assert old_exec in src
src = src.replace(old_exec, new_exec, 1)

old_idx = '''        idx = min(step + 1, len(_ACTIONS) - 1) if server_mode \\
            else min(step, len(_ACTIONS) - 1)'''
new_idx = '''        idx = min(step + 1, len(_AT) - 1) if server_mode \\
            else min(step, len(_AT) - 1)'''
assert old_idx in src
src = src.replace(old_idx, new_idx, 1)

old_copy = "        action = _copy_action(_ACTIONS[idx])"
assert old_copy in src
src = src.replace(old_copy, "        action = _copy_action(_AT[idx])", 1)

old_rows = '''        n_base_rows = len(_ACTIONS[min(idx, len(_ACTIONS) - 1)].get("hands") or []) \\
            if _X_ON else None'''
new_rows = '''        n_base_rows = len(_AT[min(idx, len(_AT) - 1)].get("hands") or []) \\
            if _X_ON else None'''
assert old_rows in src
src = src.replace(old_rows, new_rows, 1)

old_nxt = "        nxt = _ACTIONS[min(idx + 1, len(_ACTIONS) - 1)]"
assert old_nxt in src
src = src.replace(old_nxt, "        nxt = _AT[min(idx + 1, len(_AT) - 1)]", 1)

# --- Docstring bump (replace whole module docstring) ---
end_ds = src.find('"""', 3)
assert end_ds > 0
src = ('"""v73 portfolio (shop-routed: plan-0 opening + 12 continuations at '
       'step 144, yarn-keyed) on v72 stack"""' + src[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(src)
compile(src, OUT, "exec")
print(f"Generated {OUT} ({os.path.getsize(OUT):,} bytes)")

# --- Collision check: new names must not shadow stan-core globals ---
stan_names = set(re.findall(r"^def (\w+)", src, re.M))
new_names = {"_TAPES_B85", "_TAPES", "_SWITCH_STEP", "_SHOP_PLANS",
             "_selected_tape", "_AT", "_tape", "_tape_idx", "tape_locked"}
print("new-name collisions with defs:", new_names & stan_names or "NONE")
