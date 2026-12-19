"""Build v80 herd-adaptivity overhaul on the exact v79 artifact.

Forensics driving this (6 worst v77 losses, all 0-1 milk shops, none 2-milk):
- Wool-sustain boards (Ep 111566316 -$31k, 111410795 -$15k): wool $220-238 ALL
  game, milk $3-13. Opp 15S/9S vs our 8C/6S. d6 prices CANNOT discriminate
  (all seeds wool ~218-233, milk ~183-204 at step144: nothing sold yet) --
  v78's price router is dormant live. Board fate is shop-drain + opp-behavior.
- Milk-boom boards (Ep 111273237 -$29k terminal, 111680575 -$17k, milk $200+):
  opp 9-12C vs our 7-8C. Top (#1 DSM vs #2 Majkel) runs 11-12C/3S/2G.
- Dual-crash goose boards (Ep 111310836 -$25k, 111249789 -$15k): opp 5-7G.

Labor/cost laws (measured, constrain the design):
- Late HIREs cost fib-marginal $55-144/day (tapes hire 9-11/day) -- any new
  animal needing new labor is uneconomical. All v80 animals are tended by
  EXISTING scheduled ops on IDENTICAL tiles/paths (type-swap only).
- Each animal mints ~1 fertilizer/day (~$60-100) -- feeding is ALWAYS
  profitable; feed-skipping re-examined and REJECTED again (v76 -$321 stands).
- Market buys go to SHED (not carried inventory), so EOD rollover cannot
  strand swapped animals: buy->shed->pickup->place chains stay consistent
  when all three links are swapped (v1-shuttle lesson honored).

Delta (tapes byte-preserved; additive code only; deterministic on shared
state => mirror-safe):

1. _V80_COWSUB (12C/2S/3G on milk-drain plan0 boards):
   Milk sustains iff town drains it: PIZZA/ICE_CREAM/SMOOTHIE shops drain 6
   milk/day each. First-2 shops with >=2 milk shops (9.4% of boards, no yarn
   by construction since yarn pairs route to shop plans) => flip the three
   d8/d9 sheep buys to cows (s196 2S->2C, s217 1S->1C, s226 1S->1C) with
   their paired PICKUPs (s197/s198/s222/s252) and PLACEs
   (s201/s213/s229/s258). Same headcount (17), same tiles/paths/feed, -$300
   cash (cows $400 < sheep $500). Result 12C/2S/3G ~= top's 11-12C/3S/2G.
   Graceful: exact-op match + hands-index guards; weed-repair-shifted ops
   simply stay sheep (valid, no strand).

2. _V80_WOOLPRED (predatory wool dump vs sheep-heavy opps):
   When opp_sheep - my_sheep >= 2 (visible public farm census) on plan0
   family (tape_idx 0, wool-minority herd), append SELL WOOL full stock into
   free slots (sells-first reorder), exec 240-700. Logic: shared wool price
   pays both sides equally, so a crash destroys opp's sheep-volume income
   MORE than ours (15S loses $66k while our 6S loses $26k => +$40k relative
   swing; their fert/cow/egg base cannot cover it). At $1 floor our dumps
   don't stick (spec) but earn $1 (harmless). Vs restrained/small-sheep opps
   and in mirror (diff 0) it is dormant. Never drops tape orders (free slots
   only).
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v79.py")
OUT = os.path.join(ROOT, "build", "main_v80.py")
TAR = os.path.join(ROOT, "build", "submission_v80.tar.gz")

V80_CODE = '''
_V80_COWSUB_ON = False  # ABLATED 2026-09-24: 3-2 on firing boards (+$19.7k /
  # -$17.7k) -- 2-milk first-2 shops do NOT predict wool fate (later shops /
  # behavior decide; seed13 lost -$12.6k to 4th-shop YARN). Breakeven gamble
  # with +/-$12k variance. Code kept dormant (cf _V76_FEEDSKIP_ON precedent).
_V80_MILK_SHOPS = ("PIZZA_SHOP", "ICE_CREAM_SHOP", "SMOOTHIE_SHOP")
_V80_COWSUB_BUYS = {196: 2, 217: 1, 226: 1}
_V80_COWSUB_PICKUPS = {197: 4, 198: 5, 222: 2, 252: 0}
_V80_COWSUB_PLACES = {201: 5, 213: 4, 229: 2, 258: 0}

_V80_WOOLPRED_ON = True
_V80_WOOLPRED_FROM = 240
_V80_WOOLPRED_TO = 700
_V80_WOOLPRED_DIFF = 2


def _v80_cowsub_shops(shops):
    """True iff first-2 shops drain milk hard (>=2 of pizza/ice/smoothie)."""
    try:
        n = sum(1 for s in list(shops or [])[:2] if s in _V80_MILK_SHOPS)
    except (TypeError, AttributeError):
        return False
    return n >= 2


def _v80_cowsub(action, st):
    """v80: flip d8/d9 sheep buys+pickups+places to cows (12C/2S/3G).

    Labor-neutral: identical tiles, unit paths, op counts, headcount.
    Dormant unless latched at tape lock; graceful under weed-repair shifts."""
    if not _V80_COWSUB_ON:
        return action
    try:
        if not st.get("_cowsub"):
            return action
        t = int(st.get("exec_turn", -1))
    except (TypeError, ValueError, AttributeError):
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if t in _V80_COWSUB_BUYS:
        want = _V80_COWSUB_BUYS[t]
        for o in mkt:
            if (len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "SHEEP"
                    and int(o[2]) == want):
                o[1] = "COW"
                break
        action["market"] = mkt
        return action
    hands = action.get("hands") or []
    if t in _V80_COWSUB_PICKUPS:
        i = _V80_COWSUB_PICKUPS[t]
        if 0 <= i < len(hands):
            h = hands[i]
            if (len(h) >= 2 and h[0] == "PICKUP" and h[1] == "SHEEP"):
                h[1] = "COW"
        return action
    if t in _V80_COWSUB_PLACES:
        i = _V80_COWSUB_PLACES[t]
        if 0 <= i < len(hands):
            h = hands[i]
            if (len(h) == 2 and h[0] == "PLACE" and h[1] == "SHEEP"):
                h[1] = "COW"
        return action
    return action


def _count_sheep(farm):
    n = 0
    try:
        tiles = farm.get("tiles", []) or []
    except AttributeError:
        return 0
    for row in tiles:
        for tile in row or []:
            if isinstance(tile, dict) and tile.get("animal") == "SHEEP":
                n += 1
    return n


def _v80_woolpred(action, shed, obs, exec_turn, tape_idx):
    """v80: predatory wool dump when opp out-sheeps us by >=2 (plan0 only).

    Crash destroys their volume income more than ours (shared price).
    Free slots only (never drops tape orders); dormant in mirror (diff 0)."""
    if not _V80_WOOLPRED_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V80_WOOLPRED_FROM or t > _V80_WOOLPRED_TO:
        return action
    if tape_idx != 0:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        seat = int(_get(obs, "player", 0) or 0)
        farms = list(_get(obs, "farms", []) or [])
        my = _count_sheep(farms[seat] if seat < len(farms) else {})
        opp = _count_sheep(farms[1 - seat] if (1 - seat) < len(farms) else {})
    except (TypeError, AttributeError, IndexError):
        return action
    if opp - my < _V80_WOOLPRED_DIFF:
        return action
    try:
        stock = max(0, int((shed or {}).get("WOOL", 0) or 0))
    except (TypeError, ValueError, AttributeError):
        return action
    if stock < 3:
        return action
    existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL"
                     and o[1] == "WOOL"), None)
    if existing is not None:
        try:
            existing[2] = max(int(existing[2]), int(stock))
        except (TypeError, ValueError):
            pass
    else:
        mkt.append(["SELL", "WOOL", int(stock)])
    sells = [o for o in mkt if o and o[0] == "SELL"]
    others = [o for o in mkt if not (o and o[0] == "SELL")]
    action["market"] = (sells + others)[:10]
    return action

'''

FUNC_ANCHOR = "def _wheat_guard(action, farm, shed, exec_turn):"

LOCK_ANCHOR = """            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True"""

LOCK_REPLACEMENT = """            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True
            if _V80_COWSUB_ON and st["_tape_idx"] == 0 and _v80_cowsub_shops(_shops):
                st["_cowsub"] = True"""

CALL_ANCHOR = """        if _V79_FRONTRUN_ON:
            action = _v79_frontrun(action, shed_now2, obs, st["exec_turn"])"""

CALL_REPLACEMENT = """        if _V79_FRONTRUN_ON:
            action = _v79_frontrun(action, shed_now2, obs, st["exec_turn"])
        if _V80_COWSUB_ON:
            action = _v80_cowsub(action, st)
        if _V80_WOOLPRED_ON:
            action = _v80_woolpred(action, shed_now2, obs, st["exec_turn"],
                                   st.get("_tape_idx", 0))"""

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

for name in ("_v80_cowsub", "_v80_woolpred", "_V80_COWSUB_ON",
             "_V80_WOOLPRED_ON", "_v80_cowsub_shops", "_count_sheep",
             "_V80_MILK_SHOPS", "_V80_COWSUB_BUYS"):
    assert src.count(name) == 0, name
assert src.count(FUNC_ANCHOR) == 1
assert src.count(LOCK_ANCHOR) == 1
assert src.count(CALL_ANCHOR) == 1

out = src.replace(FUNC_ANCHOR, V80_CODE.strip("\n") + "\n\n\n" + FUNC_ANCHOR, 1)
out = out.replace(LOCK_ANCHOR, LOCK_REPLACEMENT, 1)
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v80 herd adaptivity (shop-gated 12C cowsub + opp-conditional wool '
       'predation) on v79 stack"""' + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))


def get_blob(text, var):
    marker = '_%s = "' % var
    i = text.find(marker)
    j = text.find('"', i + len(marker))
    return text[i + len(marker):j]


for var in ("ROUTE_B85", "TAPES_B85"):
    assert get_blob(src, var) == get_blob(out, var), var
print("blobs identical to v79: OK")

print("Verifying v80 entrypoints...")
spec = importlib.util.spec_from_file_location("v80_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V80_COWSUB_ON is False and mod._V80_WOOLPRED_ON is True
assert callable(mod._v80_cowsub) and callable(mod._v80_woolpred)

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None

# Unit checks: shop predicate.
assert mod._v80_cowsub_shops(("PIZZA_SHOP", "ICE_CREAM_SHOP")) is True
assert mod._v80_cowsub_shops(("SMOOTHIE_SHOP", "PIZZA_SHOP")) is True
assert mod._v80_cowsub_shops(("YARN_STORE", "SMOOTHIE_SHOP")) is False
assert mod._v80_cowsub_shops(("BAKERY", "PET_CAFE")) is False
assert mod._v80_cowsub_shops(("FARMERS_MARKET", "PIZZA_SHOP")) is False
assert mod._v80_cowsub_shops(()) is False

# Unit checks: cowsub swaps (exercise with flag forced on; ships OFF).
mod._V80_COWSUB_ON = True
st = {"_cowsub": True, "exec_turn": 196}
a = {"market": [["BUY_ANIMAL", "SHEEP", 2], ["HIRE"]], "hands": []}
assert mod._v80_cowsub(a, st)["market"][0] == ["BUY_ANIMAL", "COW", 2]
st = {"_cowsub": True, "exec_turn": 197}
a = {"market": [], "hands": [[["PASS"]] * 1 for _ in range(6)]}
a["hands"][4] = ["PICKUP", "SHEEP"]
assert mod._v80_cowsub(a, st)["hands"][4] == ["PICKUP", "COW"]
st = {"_cowsub": True, "exec_turn": 201}
a = {"market": [], "hands": [["PASS"] for _ in range(6)]}
a["hands"][5] = ["PLACE", "SHEEP"]
assert mod._v80_cowsub(a, st)["hands"][5] == ["PLACE", "COW"]
# dormant without flag; wrong qty untouched; short hands safe.
assert mod._v80_cowsub({"market": [["BUY_ANIMAL", "SHEEP", 2]],
                        "hands": []},
                       {"exec_turn": 196})["market"][0][1] == "SHEEP"
assert mod._v80_cowsub({"market": [["BUY_ANIMAL", "SHEEP", 1]],
                        "hands": []},
                       {"_cowsub": True, "exec_turn": 196})["market"][0][1] \
    == "SHEEP"
assert mod._v80_cowsub({"market": [], "hands": [["PASS"]]},
                       {"_cowsub": True, "exec_turn": 197}) == \
    {"market": [], "hands": [["PASS"]]}
# product PLACE with qty untouched.
st = {"_cowsub": True, "exec_turn": 229}
a = {"market": [], "hands": [["PASS"], ["PASS"], ["PLACE", "WOOL", 4]]}
assert mod._v80_cowsub(a, st)["hands"][2] == ["PLACE", "WOOL", 4]
mod._V80_COWSUB_ON = False  # ships dormant (ablated breakeven gamble).

# Unit checks: woolpred.
def _obs(my_sheep, opp_sheep):
    def _tiles(n):
        tiles = [[None] * 10 for _ in range(10)]
        for k in range(n):
            tiles[k // 10][k % 10] = {"kind": "PASTURE", "animal": "SHEEP"}
        return tiles
    return {"player": 0,
            "farms": [{"money": 0, "tiles": _tiles(my_sheep)},
                      {"money": 0, "tiles": _tiles(opp_sheep)}],
            "market": {"prices": {"WOOL": 220}}}

r = mod._v80_woolpred({"market": []}, {"WOOL": 9}, _obs(6, 12), 300, 0)
assert r == {"market": [["SELL", "WOOL", 9]]}, r
# mirror dormant.
assert mod._v80_woolpred({"market": []}, {"WOOL": 9}, _obs(6, 6), 300, 0) == \
    {"market": []}
# diff 1 dormant.
assert mod._v80_woolpred({"market": []}, {"WOOL": 9}, _obs(6, 7), 300, 0) == \
    {"market": []}
# non-plan0 dormant.
assert mod._v80_woolpred({"market": []}, {"WOOL": 9}, _obs(6, 12), 300, 9) == \
    {"market": []}
# off-window dormant; thin shed dormant; full slots dormant.
assert mod._v80_woolpred({"market": []}, {"WOOL": 9}, _obs(6, 12), 100, 0) == \
    {"market": []}
assert mod._v80_woolpred({"market": []}, {"WOOL": 2}, _obs(6, 12), 300, 0) == \
    {"market": []}
full = {"market": [["HIRE"]] * 10}
assert mod._v80_woolpred(dict(market=[["HIRE"]] * 10), {"WOOL": 9},
                         _obs(6, 12), 300, 0) == full
# existing wool sell maxed.
r = mod._v80_woolpred({"market": [["SELL", "WOOL", 3], ["HIRE"]]},
                      {"WOOL": 9}, _obs(6, 12), 300, 0)
assert r["market"][0] == ["SELL", "WOOL", 9], r
print("Smoke passed (incl. v80 unit checks + 2-arg server entrypoint).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))
