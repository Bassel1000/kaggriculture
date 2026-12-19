"""Build v83 feed-rescue heartbeat + wheat floor on v82.

Root cause (v82 15h live: same wall as v81; 3x -$17-20k losses dissected):
- d0-6: our s1 cow escapes after feed gap (shed wheat hits 0 -> feeder
  PICKUPs fail -> FEED no-ops 2 days -> escape, EMPTY_PASTURE forever) and
  the d2 cow buy fails $31 short with empty shed. Opp places 4C by d6 with
  shed buffer intact; vicious cycle (fewer cows -> less fert -> less cash).
- Engine truth: FEED = unit ON animal tile + wheat in THAT unit's inventory;
  EOD escape at consecutive_unfed>=2; PICKUP/DROP need shed-adjacent tiles;
  PLACE needs standing on unoccupied matching structure.

Design (outer wrapper appended after v82 bind; new names only):
1. _FEEDRESCUE: every turn audit own animal tiles for consecutive_unfed>=1
   (will escape if missed again). Hijack NEAREST unit: fetch wheat via shed
   if carrier lacks it (abort if shed dry), walk to tile, FEED, verify,
   walk home, release. One rescue at a time + queue; step<670; 20-turn
   timeout. Mirror-symmetric (fires identically) - verify bench pattern.
2. _WHEATFLOOR: drop scheduled SELL WHEAT when shed wheat<12 and step<600
   (poverty only; terminal must dump). Prevents selling the feed buffer.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v82.py")
OUT = os.path.join(ROOT, "build", "main_v83.py")
TAR = os.path.join(ROOT, "build", "submission_v83.tar.gz")

V83_CODE = '''

_V83_ON = True
_V83_RESCUE_ON = True
_V83_FLOOR_ON = False  # ABLATED 2026-09-27: floor-only -2908 (0-8) vs v82;
  # dropping wheat sales starves cash for buys (worse than thin buffer).
  # Code kept dormant (precedent).
_V83_STEP_MAX = 670
_V83_TIMEOUT = 20
_V83_WHEAT_FLOOR = 8
_V83_RESCUE_PATIENCE = 10
_V83_RESCUE_MAX = 8
_V83_SHED_TILES = ((4, 4), (5, 4), (4, 5), (5, 5))
_V83_FR = {}
_V83_REP = {"audits": 0, "triggers": 0, "feeds_ok": 0, "aborts": 0,
            "floor_drops": 0, "dropped_fed": 0, "impatient": 0,
            "capped": 0}


def _v83_step(obs):
    try:
        return int(obs.get("step", 0) if isinstance(obs, dict)
                   else getattr(obs, "step", 0) or 0)
    except (TypeError, ValueError):
        return 0


def _v83_seat(obs):
    try:
        return int(obs.get("player", 0) if isinstance(obs, dict)
                   else getattr(obs, "player", 0) or 0)
    except (TypeError, ValueError):
        return 0


def _v83_myfarm(obs):
    try:
        seat = _v83_seat(obs)
        farms = list((obs.get("farms", []) if isinstance(obs, dict)
                      else getattr(obs, "farms", [])) or [])
        return farms[seat] if seat < len(farms) else {}
    except (TypeError, AttributeError, IndexError):
        return {}


def _v83_shed(obs):
    try:
        priv = (obs.get("private", {}) if isinstance(obs, dict)
                else getattr(obs, "private", {})) or {}
        return dict(priv.get("shed", {}) or {})
    except (TypeError, AttributeError):
        return {}


def _v83_invs(obs):
    try:
        priv = (obs.get("private", {}) if isinstance(obs, dict)
                else getattr(obs, "private", {})) or {}
        invs = priv.get("invalues", []) or priv.get("inventories", []) or []
        return [dict(iv or {}) for iv in invs]
    except (TypeError, AttributeError):
        return []


def _v83_units(farm):
    try:
        return [list(farm.get("farmer") or [4, 4])] + [
            list(h) for h in (farm.get("hands", []) or [])]
    except (TypeError, AttributeError):
        return [[4, 4]]


def _v83_hungry(farm):
    out = []
    try:
        tiles = farm.get("tiles", []) or []
    except AttributeError:
        return out
    for y, row in enumerate(tiles):
        for x, tile in enumerate(row or []):
            if isinstance(tile, dict) and "animal" in tile:
                try:
                    if int(tile.get("consecutive_unfed", 0) or 0) >= 1 \\
                            and not tile.get("fed_today", False):
                        out.append((x, y))
                except (TypeError, ValueError):
                    continue
    return out


def _v83_greedy(pos, dst, stall):
    dx = dst[0] - pos[0]
    dy = dst[1] - pos[1]
    if dx == 0 and dy == 0:
        return ["PASS"]
    # alternate axis on stall to slide around obstacles
    if stall % 2 == 1:
        if dy != 0:
            return ["SOUTH"] if dy > 0 else ["NORTH"]
        return ["EAST"] if dx > 0 else ["WEST"]
    if dx != 0:
        return ["EAST"] if dx > 0 else ["WEST"]
    return ["SOUTH"] if dy > 0 else ["NORTH"]


def _v83_shed_adjacent(pos):
    x, y = pos[0], pos[1]
    for sx, sy in _V83_SHED_TILES:
        if abs(x - sx) + abs(y - sy) <= 1:
            return True
    return tuple(pos) in _V83_SHED_TILES


def _v83_state(seat):
    st = _V83_FR.get(seat)
    if st is None:
        st = _V83_FR[seat] = {"active": None, "queue": [], "home": None,
                              "last": None, "stall": 0}
    return st


def _v83_rescue(action, obs):
    if not (_V83_ON and _V83_RESCUE_ON):
        return action
    step = _v83_step(obs)
    if step >= _V83_STEP_MAX:
        return action
    seat = _v83_seat(obs)
    st = _v83_state(seat)
    farm = _v83_myfarm(obs)
    units = _v83_units(farm)
    try:
        ops = [list(action.get("farmer") or ["PASS"])] + [
            list(h or ["PASS"]) for h in (action.get("hands") or [])]
    except AttributeError:
        return action
    while len(ops) < len(units):
        ops.append(["PASS"])
    _V83_REP["audits"] += 1

    def _set(ui, op):
        while len(ops) <= ui:
            ops.append(["PASS"])
        ops[ui] = list(op)
        action["farmer"] = ops[0]
        action["hands"] = ops[1:len(units)] if len(units) > 1 else []

    # continue active rescue
    rec = st["active"]
    if rec is not None:
        rec["age"] = rec.get("age", 0) + 1
        if rec["age"] > _V83_TIMEOUT:
            st["active"] = None
            _V83_REP["aborts"] += 1
            return action
        ui = rec["unit"]
        pos = list(units[ui]) if ui < len(units) else None
        if pos is None:
            st["active"] = None
            return action
        if rec["phase"] == "wheat":
            if _v83_shed_adjacent(pos):
                _set(ui, ["PICKUP", "WHEAT", 3])
                rec["phase"] = "to_tile"
                rec["stall"] = 0
            else:
                _set(ui, _v83_greedy(pos, [4, 4], rec.get("stall", 0)))
                if pos == st.get("last"):
                    rec["stall"] = rec.get("stall", 0) + 1
                st["last"] = pos
            return action
        if rec["phase"] == "to_tile":
            if pos == list(rec["tile"]):
                _set(ui, ["FEED"])
                rec["phase"] = "verify"
            else:
                _set(ui, _v83_greedy(pos, rec["tile"], rec.get("stall", 0)))
                if pos == st.get("last"):
                    rec["stall"] = rec.get("stall", 0) + 1
                st["last"] = pos
            return action
        if rec["phase"] == "verify":
            tile = None
            try:
                tx, ty = rec["tile"][0], rec["tile"][1]
                tile = (farm.get("tiles", []) or [])[ty][tx]
            except (IndexError, TypeError, AttributeError):
                tile = None
            fed = bool(isinstance(tile, dict) and tile.get("fed_today"))
            if fed:
                _V83_REP["feeds_ok"] += 1
                rec["phase"] = "home"
            else:
                # feed missed (no wheat? displaced?) - retry feed once
                if pos == list(rec["tile"]):
                    invs = _v83_invs(obs)
                    inv = invs[ui] if ui < len(invs) else {}
                    try:
                        has_wheat = int(inv.get("WHEAT", 0) or 0) > 0
                    except (TypeError, ValueError):
                        has_wheat = False
                    if has_wheat and rec.get("retried", 0) < 1:
                        rec["retried"] = rec.get("retried", 0) + 1
                        _set(ui, ["FEED"])
                        return action
                st["active"] = None
                _V83_REP["aborts"] += 1
            return action
        if rec["phase"] == "home":
            if pos == list(rec.get("home") or pos):
                st["active"] = None
            else:
                _set(ui, _v83_greedy(pos, rec["home"], rec.get("stall", 0)))
            return action
        st["active"] = None
        return action

    # audit: hungry animals not already queued/active. Queued entries are
    # re-validated (fed ones dropped); rescue starts only after PATIENCE
    # turns of persistent hunger (lets the scheduled feeder do its job).
    hungry = _v83_hungry(farm)
    if hungry and step >= 1:
        fed_now = set()
        try:
            tiles_now = farm.get("tiles", []) or []
        except AttributeError:
            tiles_now = []
        for q in st["queue"]:
            try:
                tile = tiles_now[q["tile"][1]][q["tile"][0]]
            except (IndexError, TypeError):
                tile = None
            try:
                ok = isinstance(tile, dict) and (
                    int(tile.get("consecutive_unfed", 0) or 0) == 0
                    or bool(tile.get("fed_today", False)))
            except (TypeError, ValueError):
                ok = False
            if ok or "animal" not in (tile or {}):
                fed_now.add(tuple(q["tile"]))
        if fed_now:
            st["queue"] = [q for q in st["queue"]
                           if tuple(q["tile"]) not in fed_now]
            _V83_REP["dropped_fed"] += len(fed_now)
        queued = set(tuple(q["tile"]) for q in st["queue"])
        for tile_pos in hungry:
            if tuple(tile_pos) not in queued:
                st["queue"].append({"tile": list(tile_pos),
                                    "seen": step})
        _V83_REP["triggers"] += 1
    if not st["queue"]:
        return action
    if _V83_REP["feeds_ok"] + _V83_REP["aborts"] >= _V83_RESCUE_MAX:
        _V83_REP["capped"] += 1
        return action
    nxt = st["queue"][0]
    # EOD imminence gate: only hijack in the last 2h of the day. Earlier,
    # the scheduled feeder usually still comes (dropped_fed telemetry);
    # at hour>=22 an unfed==1 animal escapes tonight unless WE feed it.
    # Engine double-feed is safe (fed_today short-circuits, no wheat burned).
    if step % 24 < 22:
        _V83_REP["impatient"] += 1
        return action
    # re-validate at pop time: scheduled feeder may have fixed it.
    try:
        tile = (farm.get("tiles", []) or [])[nxt["tile"][1]][nxt["tile"][0]]
    except (IndexError, TypeError, AttributeError):
        tile = None
    try:
        still_hungry = isinstance(tile, dict) and "animal" in tile \\
            and int(tile.get("consecutive_unfed", 0) or 0) >= 1 \\
            and not tile.get("fed_today", False)
    except (TypeError, ValueError):
        still_hungry = False
    if not still_hungry:
        st["queue"].pop(0)
        _V83_REP["dropped_fed"] += 1
        return action
    nxt = st["queue"].pop(0)
    tgt = list(nxt["tile"])
    # nearest unit
    best, bestd = None, None
    for ui, pos in enumerate(units):
        try:
            d = abs(pos[0] - tgt[0]) + abs(pos[1] - tgt[1])
        except (TypeError, IndexError):
            continue
        if best is None or d < bestd:
            best, bestd = ui, d
    if best is None:
        return action
    invs = _v83_invs(obs)
    inv = invs[best] if best < len(invs) else {}
    try:
        has_wheat = int(inv.get("WHEAT", 0) or 0) > 0
    except (TypeError, ValueError):
        has_wheat = False
    st["home"] = list(units[best])
    st["last"] = list(units[best])
    if not has_wheat:
        try:
            shed_wheat = int(_v83_shed(obs).get("WHEAT", 0) or 0)
        except (TypeError, ValueError):
            shed_wheat = 0
        if shed_wheat <= 0:
            _V83_REP["aborts"] += 1
            return action  # poverty: nothing to deliver with
        st["active"] = {"unit": best, "tile": tgt, "phase": "wheat",
                        "home": list(units[best]), "age": 0, "stall": 0}
        pos = list(units[best])
        if _v83_shed_adjacent(pos):
            _set(best, ["PICKUP", "WHEAT", 3])
            st["active"]["phase"] = "to_tile"
        else:
            _set(best, _v83_greedy(pos, [4, 4], 0))
    else:
        st["active"] = {"unit": best, "tile": tgt, "phase": "to_tile",
                        "home": list(units[best]), "age": 0, "stall": 0}
        pos = list(units[best])
        if pos == tgt:
            _set(best, ["FEED"])
            st["active"]["phase"] = "verify"
        else:
            _set(best, _v83_greedy(pos, tgt, 0))
    return action


def _v83_wheatfloor(action, obs):
    if not (_V83_ON and _V83_FLOOR_ON):
        return action
    if _v83_step(obs) >= 600:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if not any(len(o or []) >= 3 and o[0] == "SELL" and o[1] == "WHEAT"
               for o in mkt):
        return action
    try:
        sw = int(_v83_shed(obs).get("WHEAT", 0) or 0)
    except (TypeError, ValueError):
        return action
    if sw >= _V83_WHEAT_FLOOR:
        return action
    try:
        money = _v82_money(obs)
    except NameError:
        money = 10 ** 9
    if money >= 500:
        return action  # rich: sale proceeds matter more than buffer
    action["market"] = [o for o in mkt
                        if not (len(o or []) >= 3 and o[0] == "SELL"
                                and o[1] == "WHEAT")]
    _V83_REP["floor_drops"] += 1
    return action


_V83_PARENT = agent


def _v83_entrypoint(observation, configuration=None):
    action = _V83_PARENT(observation, configuration)
    if not _V83_ON:
        return action
    try:
        action = _v83_wheatfloor(action, observation)
        action = _v83_rescue(action, observation)
    except Exception:
        pass
    return action


agent = _v83_entrypoint
kaggle_submission_agent = _v83_entrypoint
_kaggle_submission_entrypoint = _v83_entrypoint
'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

for name in ("_V83_ON", "_v83_rescue", "_v83_wheatfloor", "_v83_entrypoint",
             "_V83_PARENT", "_V83_FR", "_V83_REP"):
    assert src.count(name) == 0, name

out = src + V83_CODE.strip("\n") + "\n"
with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

print("Verifying v83 entrypoints...")
spec = importlib.util.spec_from_file_location("v83_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._V83_RESCUE_ON is True and mod._V83_FLOOR_ON is False
assert callable(mod._v83_entrypoint)

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

o = {"player": 0, "step": 100, "day": 4, "hour": 4,
     "farms": [{"money": 800, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [[4, 3]], "unlocked_quadrants": ["NW"],
                "hires_today": 0},
               {"money": 800, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {"WHEAT": 5}, "seeds": {}, "inventories": [{}, {}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None

# unit: hungry audit triggers rescue + hijacks nearest unit to tile.
farm_tiles = [[None] * 10 for _ in range(10)]
farm_tiles[2][2] = {"kind": "PASTURE", "animal": "COW",
                    "consecutive_unfed": 1, "fed_today": False}
o["farms"][0]["tiles"] = farm_tiles
o["private"]["inventories"] = [{"WHEAT": 2}, {}]
a = {"farmer": ["PASS"], "hands": [["PASS"]], "market": []}
base = mod._V82_PARENT(o, None) if False else None
r = mod._v83_rescue(dict(farmer=["PASS"], hands=[["PASS"]], market=[]), o)
# hour gate: step 100 (hour 4) only queues (PASS), no hijack.
assert r["hands"] == [["PASS"]]
assert mod._V83_REP["triggers"] >= 1
# step 118 (hour 22), still hungry -> nearest unit (hand at [4,3])
# goes for wheat (carries none, shed-adjacent -> PICKUP WHEAT 3).
o["step"] = 118
r = mod._v83_rescue(dict(farmer=["PASS"], hands=[["PASS"]], market=[]), o)
assert r["hands"] == [["PICKUP", "WHEAT", 3]], r["hands"]
assert r["farmer"] == ["PASS"]
# wheat floor ships OFF (ablated); exercise with flag forced on.
mod._V83_FLOOR_ON = True
# wheat floor: shed 5 < 8 drops SELL WHEAT before step 600 (poor: $100).
a2 = {"farmer": ["PASS"], "hands": [],
      "market": [["SELL", "WHEAT", 6], ["HIRE"]]}
o["step"] = 300
o["farms"][0]["money"] = 100
assert mod._v83_wheatfloor(a2, o)["market"] == [["HIRE"]]
assert mod._V83_REP["floor_drops"] >= 1
# rich ($800): sale kept even with low shed.
o["farms"][0]["money"] = 800
a2b = {"farmer": ["PASS"], "hands": [],
       "market": [["SELL", "WHEAT", 6], ["HIRE"]]}
assert mod._v83_wheatfloor(a2b, o)["market"] == [["SELL", "WHEAT", 6],
                                                 ["HIRE"]]
o["step"] = 700
a3 = {"farmer": ["PASS"], "hands": [],
      "market": [["SELL", "WHEAT", 6], ["HIRE"]]}
assert mod._v83_wheatfloor(a3, o)["market"] == [["SELL", "WHEAT", 6],
                                                ["HIRE"]]
mod._V83_FLOOR_ON = False  # ships dormant.
print("Smoke passed (incl. v83 unit checks + all entrypoints).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))
