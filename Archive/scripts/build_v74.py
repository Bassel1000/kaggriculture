"""Build v74 cash-flow-hardened portfolio on the exact v73 artifact.

Delta ON TOP of build/main_v73.py (byte-preserved except payloads+docstring):
1. Opening 30-flip: step-0 market in the base tape AND all 11 shop tapes
   changes from [BUY WHEAT 13, SELL WHEAT 13, BUY WHEAT 13] (yhay81 plan-0)
   to [BUY WHEAT 13, BUY WHEAT 30, SELL WHEAT 30] (current ladder meta:
   Less/KTAcosmo/Sho 562xxxxx). Same net inventory (+13 wheat), +$52 cash
   from buy-buy-sell price-impact ordering. Fixes the s25 bankruptcy
   ($0 -> missed d1 hires -> 4-cow deficit -> -$100k blowouts) seen in all
   10 downloaded v73 blowout replays.
2. SELL-first reorder: every step's market ops in every tape are stably
   partitioned so SELLs emit before BUYs/HIREs (same multiset, same count).
   Sells fund same-step buys/hires, so hire/cow ops no longer fail on
   tight-cash steps. Mirror-safe: deterministic, both seats latch identical
   tapes, so self-play stays tied.

Blast radius: all games (opening is steps 0-143, shared by every tape).
Expected: mirror ties preserved, never worse than v73, bankruptcy boards
flip from -$100k to mirror-like.
"""
import base64
import json
import os
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v73.py")
OUT = os.path.join(ROOT, "build", "main_v74.py")

OLD_S0 = [["BUY_PRODUCT", "WHEAT", 13], ["SELL", "WHEAT", 13],
          ["BUY_PRODUCT", "WHEAT", 13]]
NEW_S0 = [["BUY_PRODUCT", "WHEAT", 13], ["BUY_PRODUCT", "WHEAT", 30],
          ["SELL", "WHEAT", 30]]


def sell_first(market):
    """Stable partition: SELL ops first, everything else (incl []) after."""
    sells = [o for o in market if isinstance(o, list) and len(o) > 0
             and o[0] == "SELL"]
    rest = [o for o in market if not (isinstance(o, list) and len(o) > 0
                                      and o[0] == "SELL")]
    return sells + rest


def transform(tape, name):
    assert tape[0].get("market") == OLD_S0, (name, tape[0].get("market"))
    n_reorder = 0
    for i, step in enumerate(tape):
        if i == 0:
            continue  # s0 keeps BUY/BUY/SELL pump-then-dump order (see below)
        mk = step.get("market") or []
        new_mk = sell_first(mk)
        if new_mk != mk:
            n_reorder += 1
            step["market"] = new_mk
    tape[0]["market"] = [list(o) for o in NEW_S0]
    return n_reorder


def enc(obj):
    raw = json.dumps(obj, separators=(",", ":")).encode("utf-8")
    return base64.b85encode(zlib.compress(raw, 9)).decode("ascii")


src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")


def get_blob(var):
    marker = '_%s = "' % var
    i = src.find(marker)
    assert i > 0, var
    j = src.find('"', i + len(marker))
    assert j > i, var
    return i, j, src[i + len(marker):j]


ri, rj, route_b85 = get_blob("ROUTE_B85")
ti, tj, tapes_b85 = get_blob("TAPES_B85")

base = json.loads(zlib.decompress(base64.b85decode(route_b85)).decode("utf-8"))
assert len(base) == 720, len(base)
tapes = json.loads(zlib.decompress(base64.b85decode(tapes_b85)).decode("utf-8"))
assert sorted(tapes.keys(), key=int) == ["2", "3", "4", "5", "6", "7", "8",
                                         "9", "10", "11", "12"], sorted(tapes)

n0 = transform(base, "base")
print("base: s0 flipped, %d steps reordered" % n0)
total = n0
for k in sorted(tapes.keys(), key=int):
    assert len(tapes[k]) == 720, (k, len(tapes[k]))
    n = transform(tapes[k], "tape" + k)
    total += n
    print("tape %s: s0 flipped, %d steps reordered" % (k, n))
print("total reordered steps:", total)

new_route = enc(base)
new_tapes = enc({k: tapes[k] for k in tapes})
assert '"' not in new_route and '"' not in new_tapes, "b85 quote leak"

# Round-trip verify against the OLD blobs' key sets / lengths.
rt_base = json.loads(zlib.decompress(base64.b85decode(new_route)).decode("utf-8"))
rt_tapes = json.loads(zlib.decompress(base64.b85decode(new_tapes)).decode("utf-8"))
assert len(rt_base) == 720 and rt_base[0]["market"] == NEW_S0
assert sorted(rt_tapes.keys(), key=int) == sorted(tapes.keys(), key=int)
for k in rt_tapes:
    assert len(rt_tapes[k]) == 720 and rt_tapes[k][0]["market"] == NEW_S0, k
# Multiset preservation: same ops per step, only reordered (+s0 swap).
old_base = json.loads(zlib.decompress(base64.b85decode(route_b85)).decode("utf-8"))
for i, (a, b) in enumerate(zip(old_base, rt_base)):
    if i == 0:
        continue
    assert sorted(map(json.dumps, a.get("market") or [])) == \
        sorted(map(json.dumps, b.get("market") or [])), i

out = src[:ri] + '_ROUTE_B85 = "' + new_route + '"' + src[rj + 1:]
# _TAPES_B85 offsets shifted; re-locate in `out`.
marker = '_TAPES_B85 = "'
oi = out.find(marker)
oj = out.find('"', oi + len(marker))
out = out[:oi] + marker + new_tapes + '"' + out[oj + 1:]

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v74 cash-flow portfolio (30-flip opening + SELL-first markets) '
       'on v73 stack"""' + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))
print("route b85: {:,} -> {:,} chars; tapes b85: {:,} -> {:,} chars".format(
    len(route_b85), len(new_route), len(tapes_b85), len(new_tapes)))
