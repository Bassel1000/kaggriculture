"""Build v82 herdmatch (reactive copycat + self-healing chain) on v81.

Forensics (5 worst v81 losses vs 2000+ Elo, ALL same signature):
- Opp out-places us early (4C vs 2C at d6) via funded d2-3 buys; we strand
  (s65 cow buy fails $31 short; s1 cow escapes after feed gap) leaving
  EMPTY_PASTUREs; opp scales to 12C/5S or 8C/9S while we stall at 9-13 head.
- Engine truth (pinned 1.32.7 source): FEED needs unit ON animal tile + wheat
  in THAT unit's inventory; EOD escape at consecutive_unfed>=2; market buys go
  to SHED (EOD-proof); pastures are species-fungible; PLACE/PICKUP arg swaps
  on identical tiles/paths are labor-neutral.

Design (outer wrapper appended after v81's final bind; zero anchor risk;
new names only; content/state-triggered, NO turn mapping):
1. _HM_BUY (copycat direction): BUY SHEEP->COW iff opp_cows-my_cows>=2;
   BUY COW->SHEEP iff opp_sheep-my_sheep>=2 AND money>=600 (expensive dir).
   GOOSE never touched (coop constraint). Census = public farms[] tiles.
2. _HM_PICKUP (self-healing): PICKUP <A> -> <B> iff shed[A]==0 and shed[B]>0
   (B = max-stock other animal). Fixes stranded/mistimed pickups; dormant
   when healthy (scheduled stock present).
3. _HM_PLACE (self-healing): PLACE <A> at unit u -> <B> iff inv[u] lacks A
   and carries B (max qty). Delivers whatever is actually carried.
Mirror: healthy => byte-identical actions (ties hold; weeds symmetric).
Live: matches expanders' mix (revealed preference) + heals stalls.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v81.py")
OUT = os.path.join(ROOT, "build", "main_v82.py")
TAR = os.path.join(ROOT, "build", "submission_v82.tar.gz")

V82_CODE = '''

_V82_ON = True
_V82_DIFF = 2
_V82_COW_MONEY = 600
_V82_ANIMALS = ("COW", "SHEEP")


def _v82_count(farm, animal):
    n = 0
    try:
        tiles = farm.get("tiles", []) or []
    except AttributeError:
        return 0
    for row in tiles:
        for tile in row or []:
            if isinstance(tile, dict) and tile.get("animal") == animal:
                n += 1
    return n


def _v82_diffs(obs):
    try:
        seat = int(obs.get("player", 0) if isinstance(obs, dict)
                   else getattr(obs, "player", 0) or 0)
        farms = list((obs.get("farms", []) if isinstance(obs, dict)
                      else getattr(obs, "farms", [])) or [])
        my = farms[seat] if seat < len(farms) else {}
        opp = farms[1 - seat] if (1 - seat) < len(farms) else {}
    except (TypeError, AttributeError, IndexError):
        return 0, 0
    dc = _v82_count(opp, "COW") - _v82_count(my, "COW")
    ds = _v82_count(opp, "SHEEP") - _v82_count(my, "SHEEP")
    return dc, ds


def _v82_shed(obs):
    try:
        priv = (obs.get("private", {}) if isinstance(obs, dict)
                else getattr(obs, "private", {})) or {}
        return dict(priv.get("shed", {}) or {})
    except (TypeError, AttributeError):
        return {}


def _v82_invs(obs):
    try:
        priv = (obs.get("private", {}) if isinstance(obs, dict)
                else getattr(obs, "private", {})) or {}
        invs = priv.get("inventories", []) or []
        return [dict(iv or {}) for iv in invs]
    except (TypeError, AttributeError):
        return []


def _v82_money(obs):
    try:
        seat = int(obs.get("player", 0) if isinstance(obs, dict)
                   else getattr(obs, "player", 0) or 0)
        farms = list((obs.get("farms", []) if isinstance(obs, dict)
                      else getattr(obs, "farms", [])) or [])
        farm = farms[seat] if seat < len(farms) else {}
        return float(farm.get("money", 0) or 0)
    except (TypeError, AttributeError, IndexError, ValueError):
        return 0.0


def _v82_hm_buy(action, obs):
    dc, ds = _v82_diffs(obs)
    if dc < _V82_DIFF and ds < _V82_DIFF:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    money = _v82_money(obs)
    changed = False
    for o in mkt:
        if len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "SHEEP" \\
                and dc >= _V82_DIFF:
            o[1] = "COW"
            changed = True
        elif len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "COW" \\
                and ds >= _V82_DIFF and money >= _V82_COW_MONEY:
            o[1] = "SHEEP"
            changed = True
    if changed:
        action["market"] = mkt
    return action


def _v82_hm_pickup(action, obs):
    try:
        hands = [action.get("farmer")] + list(action.get("hands") or [])
    except AttributeError:
        return action
    if not any(len(h or []) >= 2 and (h or [])[0] == "PICKUP"
               and len(h or []) == 2 and (h or [])[1] in _V82_ANIMALS
               for h in hands):
        return action
    shed = _v82_shed(obs)
    try:
        stock = {a: max(0, int(shed.get(a, 0) or 0)) for a in _V82_ANIMALS}
    except (TypeError, ValueError):
        return action
    for h in hands:
        if not (h and len(h) == 2 and h[0] == "PICKUP"
                and h[1] in _V82_ANIMALS):
            continue
        want = h[1]
        if stock.get(want, 0) > 0:
            continue
        alt = [a for a in _V82_ANIMALS if a != want and stock.get(a, 0) > 0]
        if alt:
            alt.sort(key=lambda a: (-stock[a], a))
            h[1] = alt[0]
    return action


def _v82_hm_place(action, obs):
    try:
        units = [action.get("farmer")] + list(action.get("hands") or [])
    except AttributeError:
        return action
    if not any(u and len(u) == 2 and u[0] == "PLACE" and u[1] in _V82_ANIMALS
               for u in units):
        return action
    invs = _v82_invs(obs)
    for ui, u in enumerate(units):
        if not (u and len(u) == 2 and u[0] == "PLACE"
                and u[1] in _V82_ANIMALS):
            continue
        inv = invs[ui] if ui < len(invs) else {}
        try:
            have = {a: max(0, int(inv.get(a, 0) or 0)) for a in _V82_ANIMALS}
        except (TypeError, ValueError):
            continue
        if have.get(u[1], 0) > 0:
            continue
        alt = [a for a in _V82_ANIMALS if a != u[1] and have.get(a, 0) > 0]
        if alt:
            alt.sort(key=lambda a: (-have[a], a))
            u[1] = alt[0]
    return action


_V82_PARENT = agent


def _v82_entrypoint(observation, configuration=None):
    action = _V82_PARENT(observation, configuration)
    if not _V82_ON:
        return action
    try:
        action = _v82_hm_buy(action, observation)
        action = _v82_hm_pickup(action, observation)
        action = _v82_hm_place(action, observation)
    except Exception:
        pass
    return action


agent = _v82_entrypoint
kaggle_submission_agent = _v82_entrypoint
_kaggle_submission_entrypoint = _v82_entrypoint
'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

for name in ("_V82_ON", "_v82_hm_buy", "_v82_hm_pickup", "_v82_hm_place",
             "_v82_entrypoint", "_V82_PARENT", "_v82_diffs", "_v82_count"):
    assert src.count(name) == 0, name

out = src + V82_CODE.strip("\n") + "\n"
with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

print("Verifying v82 entrypoints...")
spec = importlib.util.spec_from_file_location("v82_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V82_ON is True
assert callable(mod._v82_entrypoint)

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
assert mod._kaggle_submission_entrypoint(o, None)["market"] is not None


def _obs2(my_c, my_s, opp_c, opp_s, shed, invs, money):
    def _tiles(nc, ns):
        tiles = [[None] * 10 for _ in range(10)]
        k = 0
        for _ in range(nc):
            tiles[k // 10][k % 10] = {"kind": "PASTURE", "animal": "COW"}
            k += 1
        for _ in range(ns):
            tiles[k // 10][k % 10] = {"kind": "PASTURE", "animal": "SHEEP"}
            k += 1
        return tiles
    return {"player": 0,
            "farms": [{"money": money, "tiles": _tiles(my_c, my_s)},
                      {"money": 0, "tiles": _tiles(opp_c, opp_s)}],
            "private": {"shed": dict(shed), "inventories": list(invs)}}


# buy flips.
o = _obs2(2, 2, 6, 2, {}, [{}], 800)  # cow diff 4
a = {"market": [["BUY_ANIMAL", "SHEEP", 2], ["HIRE"]], "hands": []}
assert mod._v82_hm_buy(a, o)["market"][0] == ["BUY_ANIMAL", "COW", 2]
o = _obs2(2, 2, 2, 6, {}, [{}], 800)  # sheep diff 4, money ok
a = {"market": [["BUY_ANIMAL", "COW", 1]], "hands": []}
assert mod._v82_hm_buy(a, o)["market"][0] == ["BUY_ANIMAL", "SHEEP", 1]
o = _obs2(2, 2, 2, 6, {}, [{}], 100)  # money gate blocks expensive flip
a = {"market": [["BUY_ANIMAL", "COW", 1]], "hands": []}
assert mod._v82_hm_buy(a, o)["market"][0] == ["BUY_ANIMAL", "COW", 1]
o = _obs2(2, 2, 3, 3, {}, [{}], 800)  # parity dormant
a = {"market": [["BUY_ANIMAL", "SHEEP", 2]], "hands": []}
assert mod._v82_hm_buy(a, o)["market"][0] == ["BUY_ANIMAL", "SHEEP", 2]
o = _obs2(2, 2, 6, 2, {}, [{}], 800)  # geese never touched
a = {"market": [["BUY_ANIMAL", "GOOSE", 2]], "hands": []}
assert mod._v82_hm_buy(a, o)["market"][0] == ["BUY_ANIMAL", "GOOSE", 2]

# pickup healing.
o = _obs2(2, 2, 2, 2, {"COW": 1}, [{}], 800)
a = {"farmer": ["PICKUP", "SHEEP"], "hands": [], "market": []}
assert mod._v82_hm_pickup(a, o)["farmer"] == ["PICKUP", "COW"]
o = _obs2(2, 2, 2, 2, {"SHEEP": 1}, [{}], 800)
a = {"farmer": ["PICKUP", "SHEEP"], "hands": [], "market": []}
assert mod._v82_hm_pickup(a, o)["farmer"] == ["PICKUP", "SHEEP"]
o = _obs2(2, 2, 2, 2, {}, [{}], 800)
a = {"farmer": ["PICKUP", "SHEEP"], "hands": [], "market": []}
assert mod._v82_hm_pickup(a, o)["farmer"] == ["PICKUP", "SHEEP"]
o = _obs2(2, 2, 2, 2, {"COW": 1}, [{}], 800)  # qty pickups untouched
a = {"farmer": ["PICKUP", "WHEAT", 5], "hands": [], "market": []}
assert mod._v82_hm_pickup(a, o)["farmer"] == ["PICKUP", "WHEAT", 5]

# place healing.
o = _obs2(2, 2, 2, 2, {}, [{"COW": 1}], 800)
a = {"farmer": ["PLACE", "SHEEP"], "hands": [], "market": []}
assert mod._v82_hm_place(a, o)["farmer"] == ["PLACE", "COW"]
o = _obs2(2, 2, 2, 2, {}, [{"SHEEP": 1}], 800)
a = {"farmer": ["PLACE", "SHEEP"], "hands": [], "market": []}
assert mod._v82_hm_place(a, o)["farmer"] == ["PLACE", "SHEEP"]
o = _obs2(2, 2, 2, 2, {}, [{"COW": 1}], 800)  # product place untouched
a = {"farmer": ["PLACE", "WOOL", 4], "hands": [], "market": []}
assert mod._v82_hm_place(a, o)["farmer"] == ["PLACE", "WOOL", 4]
print("Smoke passed (incl. v82 unit checks + all entrypoints).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))
