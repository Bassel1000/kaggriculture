"""Build early-sheep sparring bot (TEST ONLY, never submit).

Takes build/main_v68.py (v68a, triage only) and patches its decoded schedule
blob: all d4-d6 cow buys become sheep buys, with matching PICKUP/PLACE ops.

Windows: market BUY_ANIMAL COW->SHEEP for blob steps [90, 170]
(buys s96 x1, s154 x1, s157 x4 = 6 sheep); field PICKUP/PLACE COW->SHEEP for
blob steps [90, 195]. Later buys (s168, s192, s248) stay cows.
Result: ~10S/5C herd by d10 on 15 schedule pastures — mimics ladder
sheep-heavy beaters (6-10S by s240) so the v68b gate can fire locally.
"""
import base64
import json
import os
import re
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v68.py")
src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

m = re.search(r'_ROUTE_B85 = "([^"]+)"', src)
assert m, "route blob not found"
route = json.loads(zlib.decompress(base64.b85decode(m.group(1))).decode("utf-8"))
assert len(route) == 720, len(route)

# Chain-consistent sets: d4 buy s96 (pickup s97, place s106) and d6 buys
# s154+s157 (pickup s160, places s164/173/178/184/190). All later chains
# (s168+ buys) stay COW, so shared downstream ops are untouched.
# Chain-consistent sets: d4 buy s96 (pickup s97, place s106) and d6 buys
# s154+s157 (pickup s160, places s164/173/178/184/190). All later chains
# (s168+ buys) stay COW, so shared downstream ops are untouched.
# EOD-SHUTTLE FIX: the farmer auto-dumps inventory at the d6->d7 rollover
# and re-pickups next morning. Pickup s168 (PICKUP COW 4) is repurposed to
# PICKUP SHEEP 4 to re-collect the 4 dumped sheep; the s168-bought cows wait
# in shed for pickup s193 (PICKUP COW 2) -> places s197/s203 (stay COW).
BUY_STEPS = {96, 154, 157}
PICKUP_SHEEP_STEPS = {97, 160, 168}
PLACE_STEPS = {106, 164, 173, 178, 184, 190}

buy_swaps = pickup_swaps = place_swaps = 0
for i, a in enumerate(route):
    if i in BUY_STEPS:
        for o in (a.get("market") or []):
            if isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "COW":
                o[1] = "SHEEP"
                buy_swaps += int(o[2])
    if i in PICKUP_SHEEP_STEPS:
        for ops in [a.get("farmer")] + list(a.get("hands") or []):
            if isinstance(ops, list) and ops and ops[0] == "PICKUP" and len(ops) >= 2 and ops[1] == "COW":
                ops[1] = "SHEEP"
                pickup_swaps += 1
    if i in PLACE_STEPS:
        for ops in [a.get("farmer")] + list(a.get("hands") or []):
            if isinstance(ops, list) and ops and ops[0] == "PLACE" and len(ops) >= 2 and ops[1] == "COW":
                ops[1] = "SHEEP"
                place_swaps += 1

print(f"buy qty swapped: {buy_swaps}, pickups: {pickup_swaps}, places: {place_swaps}")
assert buy_swaps == 6, buy_swaps
assert pickup_swaps == 3, pickup_swaps
assert place_swaps == 6, place_swaps

new_blob = base64.b85encode(zlib.compress(json.dumps(route).encode("utf-8"), 9)).decode("ascii")
out = src.replace(m.group(1), new_blob, 1)
if out.startswith('"""v68'):
    eol = out.find("\n")
    out = '"""sheep-sparring bot (TEST ONLY): v68a + d4-d6 cow->sheep blob swap (~10S/5C). NEVER SUBMIT.' + out[eol:]

dst = os.path.join(ROOT, "rivals", "sheep_spar.py")
with open(dst, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, dst, "exec")
print(f"Generated {dst} ({os.path.getsize(dst):,} bytes)")
