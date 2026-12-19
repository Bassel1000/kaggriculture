"""Build v68 Grandmaster Titan Agent.

Safe delta-build ON TOP of the exact on-disk v67 artifact:
- Takes build/main_v67.py verbatim (stan core + all v67 wrapper logic byte-preserved).
- Applies ONE surgical delta: Shed-Cap Triage (clone-gated, additive only).

Rationale (v67 live forensics, 8 worst-loss replays):
- From ~step 480 on crash boards the shed pins at cap 100 (6-13 steps >= 95)
  while wool ($190-250) waits multi-day in shed and fresh wool/milk inflow
  overflows into EOD discard. Each discarded wool @ ~$240 dwarfs the $1
  crashed straw/milk occupying the same cap space.
- Mid-game SELL steps only use 0-6 of 10 order slots, so dumping the cheapest
  produce into free slots is accounting-clean: it never touches the stan
  front-run/repay state (which only tracks schedule-emitted orders) and it
  cannot crowd out schedule sales.
- FERTILIZER is excluded (program-price cannibalization, same reason as
  _IDLE_COLLECT=false). Animals excluded (herd assets, not produce).
- Clone-gated (inside the existing `not is_clone` block) so mirror play stays
  byte-identical -> 100% $0 tie equity preserved.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v67.py")

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

MARK67 = "# v67 Grandmaster Wrapper Stack"
if MARK67 not in src:
    # v67 builder renamed the marker v66->v67; accept either.
    MARK67 = "# v66 Grandmaster Wrapper Stack"
assert MARK67 in src, "v67 wrapper marker not found"
head, tail = src.split(MARK67, 1)
tail = MARK67.replace("v66", "v68").replace("v67", "v68") + tail

# --- Delta 1: triage constants (insert before _suppress_low_ev_fertilizer) ---
anchor = "def _suppress_low_ev_fertilizer(action, obs):"
assert anchor in tail, "fertilizer anchor not found"
helpers = '''_TRIAGE_START = 240
_TRIAGE_END = 712
_TRIAGE_SHED_AT = 88
_TRIAGE_RESERVE = 1
_TRIAGE_MAX_ORDERS = 2
_TRIAGE_QTY = 4
_TRIAGE_ITEMS = ("MILK", "STRAWBERRY", "WHEAT", "CARROT", "TOMATO", "EGG", "MELON", "WOOL")


'''
tail = tail.replace(anchor, helpers + anchor, 1)

# --- Delta 2: triage block inside the clone-gated surge (additive only) ---
old_surge = """        # B. Peak Milk Exploitation: when milk surges and shed has surplus stock
        shed_milk = max(0, int(shed.get("MILK", 0) or 0))
        if slots_left > 0 and milk_px >= 180.0 and shed_milk >= 3:
            sell_milk_qty = min(shed_milk - 1, 6)
            if sell_milk_qty > 0:
                current_orders.append(["SELL", "MILK", sell_milk_qty])
                slots_left -= 1

        act["market"] = current_orders"""
assert old_surge in tail, "surge block not found"
new_surge = """        # B. Peak Milk Exploitation: when milk surges and shed has surplus stock
        shed_milk = max(0, int(shed.get("MILK", 0) or 0))
        if slots_left > 0 and milk_px >= 180.0 and shed_milk >= 3:
            sell_milk_qty = min(shed_milk - 1, 6)
            if sell_milk_qty > 0:
                current_orders.append(["SELL", "MILK", sell_milk_qty])
                slots_left -= 1

        # C. Shed-Cap Triage: when the shed is near cap, dump the cheapest
        # produce into free slots so premium inflow (wool/milk) is never lost
        # to EOD cap discard. Additive only: never alters schedule orders, so
        # the stan front-run/repay accounting is untouched. Cheapest-first
        # protects premium goods; FERTILIZER excluded (program price).
        if slots_left > 0 and _TRIAGE_START <= step < _TRIAGE_END:
            try:
                shed_total = sum(max(0, int(v or 0)) for v in shed.values())
            except (ValueError, TypeError):
                shed_total = 0
            if shed_total >= _TRIAGE_SHED_AT:
                priced = []
                for item in _TRIAGE_ITEMS:
                    try:
                        q = max(0, int(shed.get(item, 0) or 0))
                    except (ValueError, TypeError):
                        q = 0
                    if q > _TRIAGE_RESERVE:
                        try:
                            p = float(px.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        priced.append((p, item, q))
                priced.sort(key=lambda x: x[0])
                added = 0
                for p, item, q in priced:
                    if slots_left <= 0 or added >= _TRIAGE_MAX_ORDERS:
                        break
                    qty = min(q - _TRIAGE_RESERVE, _TRIAGE_QTY)
                    if qty > 0:
                        current_orders.append(["SELL", item, qty])
                        slots_left -= 1
                        added += 1

        act["market"] = current_orders"""
tail = tail.replace(old_surge, new_surge, 1)

# --- Docstring bump (line 0 only) ---
v68_src = head + tail
if v68_src.startswith('"""v67'):
    eol = v68_src.find("\n")
    v68_src = '"""v68 Grandmaster Titan - Shed-Cap Triage + Neg-EV Cow Feed Skip + Price-Gated Terminal + Starvation-Proof Feed Gate + Clone-Gated Surge' + v68_src[eol:]

out_v68 = os.path.join(ROOT, "build", "main_v68.py")
out_main = os.path.join(ROOT, "build", "main.py")
with open(out_v68, "w", encoding="utf-8", newline="") as f:
    f.write(v68_src)

compile(v68_src, out_v68, "exec")
print(f"Generated {out_v68} ({os.path.getsize(out_v68):,} bytes)")
print("NOTE: build/main.py NOT overwritten (v67 stays live until v68 benches clean).")

# --- Self-check: no wrapper name may shadow a stan-core global ---
stan_names = set(re.findall(r"^def (\w+)", head, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", head, re.M))
wrap_names = set(re.findall(r"^def (\w+)", tail, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", tail, re.M))
collision = (stan_names & wrap_names) - {"copy", "json"}
print("stan/wrapper name collisions:", collision or "NONE")
assert not collision, f"Name collision would clobber stan core: {collision}"
print("Collision check PASSED")
