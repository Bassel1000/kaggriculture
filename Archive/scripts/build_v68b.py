"""Build v68b Grandmaster Titan prototype (Shed-Cap Triage + Sheep-Sub).

Delta-build ON TOP of the exact on-disk v68a artifact (build/main_v68.py):
- v68a triage + all prior logic byte-preserved.
- ADDS: opponent-herd-gated substitution of the LAST cow-buy chain
  (blob step ~248 BUY COW 2 / ~249 PICKUP / ~256+261 PLACEs) into sheep.

Why this chain: herd program completes d10; the last buy is the only lever
that (a) reuses schedule-built pastures (sheep take pasture), (b) needs no
extra worker turns (pickup/place slots already exist), (c) fires late enough
(d10) to read the opponent's public herd as a crash-board proxy.
Tile-based downstream ops (FEED/CARE/COLLECT) are item-agnostic; SELL
partial-fills (engine min() semantics) so the milk program degrades
gracefully with 2 fewer cows.

Gates (ALL must pass; mirror-safe):
- clone-gated: never fires in mirror (opp herd == ours there anyway).
- opp_sheep - my_sheep >= 2 at buy time (ladder beaters show 6-10S by s240).
- my money >= $1200 (covers +$200 sheep-vs-cow delta, avoids dead chain).
- obs-step windows (shift-tolerant ranges, first-match + per-seat stage
  flags; step-0 clears flags so sequential games in one process stay clean).
- _SHEEP_SUB_FORCE=True bypass (test-only sparring artifact, never submit).

Blast radius: 2 animals. Misfire cost on normal boards ~$2-3k (bounded).
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v68.py")

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

MARK68 = "# v68 Grandmaster Wrapper Stack"
assert MARK68 in src, "v68 wrapper marker not found"
head, tail = src.split(MARK68, 1)
tail = MARK68 + tail

# --- Delta 1: substitution constants + per-seat stage flags ---
anchor = "def _suppress_low_ev_fertilizer(action, obs):"
assert anchor in tail, "fertilizer anchor not found"
helpers = '''_SHEEP_SUB_FORCE = False
_SHEEP_SUB_DIFF = 2
_SHEEP_SUB_MONEY = 1200
_SHEEP_SUB_BUY_LO = 236
_SHEEP_SUB_BUY_HI = 264
_SHEEP_SUB_PICK_LO = 242
_SHEEP_SUB_PICK_HI = 272
_SHEEP_SUB_PLACE_LO = 248
_SHEEP_SUB_PLACE_HI = 288
_SHEEP_SUB_SEATS = {}


def _v68_count_sheep(farm):
    n = 0
    try:
        for row in (farm.get("tiles", []) or []):
            for t in (row or []):
                if isinstance(t, dict) and t.get("animal") == "SHEEP":
                    n += 1
    except (AttributeError, TypeError):
        pass
    return n


'''
tail = tail.replace(anchor, helpers + anchor, 1)

# --- Delta 2: step-0 flag reset (before the early return) ---
old_zero = """    act = _stan_agent(obs)
    if step == 0:
        return act"""
assert old_zero in tail, "step-0 anchor not found"
new_zero = """    act = _stan_agent(obs)
    if step == 0:
        try:
            _SHEEP_SUB_SEATS.clear()
        except (AttributeError, TypeError):
            pass
        return act"""
tail = tail.replace(old_zero, new_zero, 1)

# --- Delta 3: substitution block after the surge/triage block ---
old_tail = """                        current_orders.append(["SELL", item, qty])
                        slots_left -= 1
                        added += 1

        act["market"] = current_orders"""
assert old_tail in tail, "surge/triage tail anchor not found"
new_tail = """                        current_orders.append(["SELL", item, qty])
                        slots_left -= 1
                        added += 1

        act["market"] = current_orders

    # 4. Sheep-Sub: copy sheep-heavy meta on the last cow-buy chain.
    # Clone-gated (mirror never fires); stage flags pair buy->pickup->places
    # across weed-repair shifts via wide obs-step windows.
    if _SHEEP_SUB_FORCE or ((not is_clone) and step < 712):
        seat_sub = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        try:
            stage = int(_SHEEP_SUB_SEATS.get(seat_sub, 0) or 0)
        except (ValueError, TypeError):
            stage = 0
        if _SHEEP_SUB_FORCE:
            gated = True
        else:
            try:
                my_farm_s = farms[seat_sub] if seat_sub < len(farms) else {}
                opp_farm_s = farms[1 - seat_sub] if (1 - seat_sub) < len(farms) else {}
                diff_s = _v68_count_sheep(opp_farm_s) - _v68_count_sheep(my_farm_s)
                money_s = float(my_farm_s.get("money", 0) or 0)
            except (ValueError, TypeError, AttributeError):
                diff_s, money_s = -99, 0.0
            gated = (diff_s >= _SHEEP_SUB_DIFF and money_s >= _SHEEP_SUB_MONEY)
        if stage == 0 and gated and _SHEEP_SUB_BUY_LO <= step <= _SHEEP_SUB_BUY_HI:
            for o in (act.get("market") or []):
                if (isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL"
                        and o[1] == "COW"):
                    try:
                        if int(o[2]) >= 1:
                            o[1] = "SHEEP"
                            _SHEEP_SUB_SEATS[seat_sub] = 1
                            stage = 1
                            break
                    except (ValueError, TypeError):
                        continue
        if stage == 1 and _SHEEP_SUB_PICK_LO <= step <= _SHEEP_SUB_PICK_HI:
            for ops in [act.get("farmer")] + list(act.get("hands") or []):
                if (isinstance(ops, list) and len(ops) >= 2 and ops[0] == "PICKUP"
                        and ops[1] == "COW"):
                    ops[1] = "SHEEP"
                    _SHEEP_SUB_SEATS[seat_sub] = 2
                    try:
                        _SHEEP_SUB_SEATS[(seat_sub, "places")] = 0
                    except (TypeError, AttributeError):
                        pass
                    stage = 2
                    break
        if stage == 2 and _SHEEP_SUB_PLACE_LO <= step <= _SHEEP_SUB_PLACE_HI:
            try:
                done_p = int(_SHEEP_SUB_SEATS.get((seat_sub, "places"), 0) or 0)
            except (ValueError, TypeError):
                done_p = 0
            for ops in [act.get("farmer")] + list(act.get("hands") or []):
                if done_p >= 2:
                    break
                if (isinstance(ops, list) and len(ops) >= 1 and ops[0] == "PLACE"
                        and len(ops) >= 2 and ops[1] == "COW"):
                    ops[1] = "SHEEP"
                    done_p += 1
            try:
                _SHEEP_SUB_SEATS[(seat_sub, "places")] = done_p
                if done_p >= 2:
                    _SHEEP_SUB_SEATS[seat_sub] = 3
            except (TypeError, AttributeError):
                pass"""
tail = tail.replace(old_tail, new_tail, 1)

# --- Docstring bump (line 0 only) ---
v68b_src = head + tail
if v68b_src.startswith('"""v68'):
    eol = v68b_src.find("\n")
    v68b_src = '"""v68b Grandmaster Titan PROTOTYPE - Sheep-Sub (herd-gated last-buy COW->SHEEP) + Shed-Cap Triage + v67 stack' + v68b_src[eol:]

out_v68b = os.path.join(ROOT, "build", "main_v68b.py")
with open(out_v68b, "w", encoding="utf-8", newline="") as f:
    f.write(v68b_src)

compile(v68b_src, out_v68b, "exec")
print(f"Generated {out_v68b} ({os.path.getsize(out_v68b):,} bytes)")
print("NOTE: build/main.py untouched (v67 live). v68b is a PROTOTYPE, not a submit candidate.")

# --- Self-check: no wrapper name may shadow a stan-core global ---
stan_names = set(re.findall(r"^def (\w+)", head, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", head, re.M))
wrap_names = set(re.findall(r"^def (\w+)", tail, re.M)) | set(re.findall(r"^(_[A-Z][A-Z0-9_]*) =", tail, re.M))
collision = (stan_names & wrap_names) - {"copy", "json"}
print("stan/wrapper name collisions:", collision or "NONE")
assert not collision, f"Name collision would clobber stan core: {collision}"
print("Collision check PASSED")
