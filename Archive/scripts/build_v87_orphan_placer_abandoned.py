"""Build v87: ORPHAN PLACER -- rescue animals stuck in the shed.

FORENSICS (2026-09-28, 6 live v86 losses dissected with
scripts/forensic_losses.py + scripts/step_diff.py):

The one structural loss (EP 114825517, -$26,366, the only loss worse than
$8k) is a PLACEMENT failure, not a strategy failure. We requested BUY_ANIMAL
9 COW + 16 SHEEP = 25 and only ever PLACED 15. From d9 to d29, 8 SHEEP + 2 COW
sat in the shed -- $4,800 of spend for nothing, because:

    kaggriculture.py:596   if op == "SELL" and item in PRODUCTS:

`PRODUCTS` excludes COW/SHEEP/GOOSE, so ANIMALS ARE UNSELLABLE. A bought animal
that never reaches a PASTURE is a total loss: no sell, no refund, no escape.
The same board: opponent Atakan held 24 pastures / 23 animals, we held 17 / 15.

Measured on the real board (this is the part that killed the two earlier
candidates):
- free pastures were NOT the constraint: 2 free at d20, 8-10 free at d12+
- hands were NOT free either: only 32% of stuck-steps had any idle hand, and
  our 9-14 hands were saturated with crop work
- yet the schedule issued 0-2 PLACE commands per day for 20 straight days

So the animals are not blocked by land or by labour in principle -- the
placement chain simply never runs. `_V87_PLACE` runs it, using ONLY hands whose
action is already ["PASS"], so it never competes with crop work. Modeled on the
proven `_v83_rescue` (same PICKUP -> walk -> PLACE -> walk-home phases, same
timeout, same all-exception fallthrough).

REJECTED WITH EVIDENCE (recorded so they are not re-tried blind):
- **Pasture ramp** (build free pastures on bare land with idle hands when
  behind): forced ablation cost ~$55k and stranded $18k of animals. Our income
  engine is CROPS; turning bare land into pasture freezes cropland. That
  `BUILD_PASTURE` is free (kaggriculture.py:499-503) does not make it free in
  land or labour.
- **Buy veto** on BUY_ANIMAL when no free pasture exists: fired 26x across 8
  replays including 7 boards with ZERO stranded animals, because a shed full
  of animals is NORMAL in transit. Gating on persistence (>=48 consecutive
  stuck-steps) then made it fire 0x everywhere -- the run counter only advances
  on steps that carry a BUY_ANIMAL, and the native schedule buys in bursts.
  Dormant and therefore worthless; the leak is placement, not purchasing.
- **Fixing v85's `_v85_space`** to require a real free PASTURE: correct in
  isolation but provably dormant (0 buys blocked on the real board -- the v85
  cap `_V85_CAP`=8 is hit at d11 while pastures still exist, and >=17 of the 25
  buys came from the NATIVE v81 schedule). Kept as a comment, not a behaviour
  change.
- Sell under-ordering / hire-eats-sale-slots / shed overflow: all measured,
  all the normal harvest-to-sell sawtooth. See docs/V87_FORENSICS.md.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v86.py")
OUT = os.path.join(ROOT, "build", "main_v87.py")
TAR = os.path.join(ROOT, "build", "submission_v87.tar.gz")

OLD_SPACE = '''def _v85_space(my):
    try:
        for row in my.get("tiles", []) or []:
            for tile in row or []:
                if tile is None:
                    return True
    except AttributeError:
        pass
    return False'''
NEW_SPACE = '''def _v85_space(my):
    """v87 NOTE (behaviour unchanged, documented): this reports True on bare
    dirt, which is not placement capacity. Fixing it is provably dormant --
    _V85_CAP=8 is hit at d11 while pastures still exist, and >=17 of the 25
    buys in EP 114825517 came from the NATIVE v81 schedule. `_V87_PLACE`
    rescues those animals instead of re-gating the purchase."""
    try:
        for row in my.get("tiles", []) or []:
            for tile in row or []:
                if tile is None:
                    return True
    except AttributeError:
        pass
    return False'''

WRAPPER = '''

# v87: orphan placer (scripts/build_v87.py).
_V87_ON = True
_V87_PLACE_ON = True
_V87_STEP_LO = 120       # placement pressure only exists once the ramp is up
_V87_STEP_HI = 660
_V87_STUCK_MIN = 3       # animals waiting in the shed before we intervene
_V87_TIMEOUT = 20       # steps before we abandon one rescue
_V87_MAX_PER_GAME = 12  # hard cap on rescue ATTEMPTS per seat (aborts count)
_V87_REP = {"placed": 0, "aborts": 0, "fires": 0}
_V87_ST = {}


def _v87_seat(obs):
    try:
        return int(obs.get("player", 0) if isinstance(obs, dict)
                   else getattr(obs, "player", 0) or 0)
    except (TypeError, AttributeError, ValueError):
        return 0


def _v87_myfarm(obs):
    try:
        seat = _v87_seat(obs)
        farms = list((obs.get("farms", []) if isinstance(obs, dict)
                      else getattr(obs, "farms", [])) or [])
        return farms[seat] if seat < len(farms) else {}
    except (TypeError, AttributeError, IndexError):
        return {}


def _v87_free_pastures(my):
    """Empty PASTURE tiles, nearest to the shed cluster first."""
    out = []
    try:
        for y, row in enumerate(my.get("tiles", []) or []):
            for x, tile in enumerate(row or []):
                if isinstance(tile, dict) and tile.get("kind") == "PASTURE" \\
                        and not tile.get("animal"):
                    out.append((abs(x - 4) + abs(y - 4), x, y))
    except AttributeError:
        return []
    out.sort()
    return [(x, y) for _, x, y in out]


def _v87_state(seat):
    st = _V87_ST.get(seat)
    if st is None:
        st = _V87_ST[seat] = {"active": None, "last": None, "stall": 0,
                              "done": 0, "seen": None}
    return st


def _v87_place(action, obs):
    """Place an animal stuck in the shed onto a free pasture.

    Only ever retasks a hand whose action is already ["PASS"], so it cannot
    take labour away from crops, watering or harvesting. Phases mirror the
    proven _v83_rescue: fetch from the shed, walk, place, walk home.
    """
    if not (_V87_ON and _V87_PLACE_ON):
        return action
    step = _v85_step(obs)
    if step < _V87_STEP_LO or step > _V87_STEP_HI:
        return action
    seat = _v87_seat(obs)
    st = _v87_state(seat)
    if st["seen"] is not None and step < st["seen"]:
        st.update({"active": None, "last": None, "stall": 0, "done": 0})
    st["seen"] = step
    if st["done"] >= _V87_MAX_PER_GAME:   # attempts per seat, hard bound
        return action
    farm = _v87_myfarm(obs)
    try:
        units = [list(farm.get("farmer") or [4, 4])] + [
            list(h) for h in (farm.get("hands") or [])]
    except AttributeError:
        return action
    try:
        ops = [list(action.get("farmer") or ["PASS"])] + [
            list(h or ["PASS"]) for h in (action.get("hands") or [])]
    except AttributeError:
        return action
    while len(ops) < len(units):
        ops.append(["PASS"])

    def _set(ui, op):
        while len(ops) <= ui:
            ops.append(["PASS"])
        ops[ui] = list(op)
        action["farmer"] = ops[0]
        action["hands"] = ops[1:len(units)] if len(units) > 1 else []

    def _walk(ui, pos, dst):
        if pos == list(dst):
            return True
        _set(ui, _v83_greedy(pos, dst, st.get("stall", 0)))
        if pos == st.get("last"):
            st["stall"] = st.get("stall", 0) + 1
        else:
            st["stall"] = 0
        st["last"] = pos
        return False

    # ---- continue an in-flight rescue -------------------------------------
    rec = st["active"]
    if rec is not None:
        rec["age"] = rec.get("age", 0) + 1
        if rec["age"] > _V87_TIMEOUT:
            st["active"] = None
            _V87_REP["aborts"] += 1
            return action
        ui = rec["unit"]
        if ui >= len(units):
            st["active"] = None
            return action
        pos = list(units[ui])
        if rec["phase"] == "fetch":
            if _v83_shed_adjacent(pos):
                _set(ui, ["PICKUP", rec["animal"], 1])
                rec["phase"] = "to_tile"
                st["stall"] = 0
            else:
                _walk(ui, pos, [4, 4])
            return action
        if rec["phase"] == "to_tile":
            if _walk(ui, pos, rec["tile"]):
                _set(ui, ["PLACE", rec["animal"], 1])
                rec["phase"] = "home"
                st["stall"] = 0
            return action
        if rec["phase"] == "home":
            _walk(ui, pos, [4, 4])
            st["active"] = None
            _V87_REP["placed"] += 1
            return action
        st["active"] = None
        return action
    # ---- start a new rescue ------------------------------------------------
    shed = _v82_shed(obs)
    stuck = []
    for a in ("COW", "SHEEP", "GOOSE"):
        try:
            n = int((shed or {}).get(a, 0) or 0)
        except (TypeError, ValueError):
            n = 0
        if n > 0:
            stuck.append((n, a))
    if sum(n for n, _ in stuck) < _V87_STUCK_MIN:
        return action
    free = _v87_free_pastures(farm)
    if not free:
        return action
    # idle hands only
    idle = [i for i in range(1, len(ops))
            if ops[i] and ops[i][0] == "PASS" and i < len(units)]
    if not idle:
        return action
    stuck.sort(key=lambda t: (-t[0], t[1]))
    animal = stuck[0][1]
    st["done"] = st.get("done", 0) + 1      # attempts, not completions:
    st["active"] = {"unit": idle[0], "animal": animal, "tile": free[0],
                    "phase": "fetch", "age": 0}
    st["stall"] = 0
    _V87_REP["fires"] += 1
    return _v87_place(action, obs)


_V87_PARENT = agent


def _v87_entrypoint(observation, configuration=None):
    action = _V87_PARENT(observation, configuration)
    if not _V87_ON:
        return action
    try:
        action = _v85_expand(action, observation)
        action = _v86_dump(action, observation)
        action = _v87_place(action, observation)
    except Exception:
        pass
    return action


agent = _v87_entrypoint
kaggle_submission_agent = _v87_entrypoint
_kaggle_submission_entrypoint = _v87_entrypoint
'''

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")
assert "_V87_" not in src and "_v87_" not in src, "v87 markers already present"
assert src.count(OLD_SPACE) == 1, "space anchor: %d" % src.count(OLD_SPACE)

out = src.replace(OLD_SPACE, NEW_SPACE)
out = ("# v87: orphan placer (animals are UNSELLABLE, kaggriculture.py:596 -- a "
       "bought animal that never reaches a PASTURE is a total loss); see "
       "scripts/build_v87.py.\n" + out + WRAPPER)
open(OUT, "w", encoding="utf-8", newline="").write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

spec = importlib.util.spec_from_file_location("v87_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
for ep in ("agent", "kaggle_submission_agent", "_kaggle_submission_entrypoint"):
    assert hasattr(mod, ep), "missing entrypoint " + ep
assert mod._V87_ON is True and mod._V87_PLACE_ON is True
assert mod._V85_EXPAND_ON is True and mod._V86_DUMP_ON is True


def _grid(free_pastures=2, animals=0):
    g = [[{"kind": "PLANT", "crop": "WHEAT"}] * 10 for _ in range(10)]
    for i in range(free_pastures):
        g[i // 10][i % 10] = {"kind": "PASTURE"}
    for i in range(free_pastures, free_pastures + animals):
        g[i // 10][i % 10] = {"kind": "PASTURE", "animal": "COW"}
    return g


def _obs(step, tiles, shed, handpos):
    return {"player": 0, "step": step, "day": step // 24, "hour": step % 24,
            "farms": [{"money": 9000.0, "tiles": tiles, "farmer": [4, 4],
                       "hands": [list(p) for p in handpos],
                       "unlocked_quadrants": ["NW", "NE", "SW", "SE"]},
                      {"money": 9000.0, "tiles": [[None] * 10 for _ in range(10)],
                       "farmer": [0, 0], "hands": [],
                       "unlocked_quadrants": ["NW"]}],
            "private": {"shed": dict(shed), "inventories": [{} for _ in handpos]},
            "market": {"prices": {"WOOL": 200}}, "town": {"unlocked_shops": []}}


def _act(hands):
    return {"farmer": ["PASS"], "hands": [list(h) for h in hands], "market": []}


# 1. below the stuck threshold -> dormant
mod._V87_ST.clear()
a = _act([["PASS"], ["PASS"]])
assert mod._v87_place(dict(a), _obs(300, _grid(2), {"SHEEP": 1}, [[0, 0], [0, 1]])) == a, \
    "1 animal is in transit, not stranded"
# 2. busy hands -> untouched (never steal crop labour)
a = _act([["WATER"], ["HARVEST"]])
assert mod._v87_place(dict(a), _obs(300, _grid(2), {"SHEEP": 3}, [[0, 0], [0, 1]])) == a, \
    "must not steal a busy hand"
# 3. no free pasture -> dormant
a = _act([["PASS"], ["PASS"]])
assert mod._v87_place(dict(a), _obs(300, _grid(0), {"SHEEP": 3}, [[0, 0], [0, 1]])) == a, \
    "nowhere to place"
# 4. outside the step window -> dormant
assert mod._v87_place(dict(a), _obs(50, _grid(2), {"SHEEP": 3}, [[0, 0], [0, 1]])) == a
# 5. THE FIX: 3 stuck + free pasture + idle hand -> a rescue starts
mod._V87_ST.clear()
mod._V87_REP.update({"placed": 0, "aborts": 0, "fires": 0})
out = mod._v87_place(dict(a), _obs(300, _grid(2), {"SHEEP": 3}, [[4, 5], [0, 0]]))
assert out["hands"] != a["hands"], "idle hand should be retasked: %s" % out
assert mod._V87_REP["fires"] == 1, "rescue should have started"
# 6. end-to-end: drive the phases to an actual PLACE. The engine moves the
# hand, so the test simulates the step's motion and feeds the new position.
mod._V87_ST.clear()
mod._V87_REP.update({"placed": 0, "aborts": 0, "fires": 0})
MOVE = {"EAST": (1, 0), "WEST": (-1, 0), "NORTH": (0, -1), "SOUTH": (0, 1)}
pos = [4, 5]
placed = False
for i in range(40):
    o = _obs(300 + i, _grid(2), {"SHEEP": 3}, [pos, [0, 0]])
    out = mod._v87_place(_act([["PASS"], ["PASS"]]), o)
    h0 = out["hands"][0]
    if h0 and h0[0] == "PLACE":
        placed = True
    elif h0 and h0[0] in MOVE:
        pos[0] += MOVE[h0[0]][0]
        pos[1] += MOVE[h0[0]][1]
    if placed:
        break
assert placed, "rescue never reached PLACE; report=%s" % mod._V87_REP
# the completion counter ticks on the following step, when the hand walks home
o = _obs(340, _grid(2, 1), {"SHEEP": 2}, [pos, [0, 0]])
mod._v87_place(_act([["PASS"], ["PASS"]]), o)
assert mod._V87_REP["placed"] == 1, \
    "one rescue should complete, got %s" % mod._V87_REP
# the fetch phase must actually issue PICKUP <animal> off the shed
mod._V87_ST.clear()
mod._V87_REP.update({"placed": 0, "aborts": 0, "fires": 0})
o = _obs(300, _grid(2), {"SHEEP": 3}, [[4, 5], [0, 0]])
out = mod._v87_place(_act([["PASS"], ["PASS"]]), o)
assert any(h and h[0] == "PICKUP" and h[1] in ("COW", "SHEEP", "GOOSE")
           for h in out["hands"]), "must PICKUP from the shed: %s" % out["hands"]
# the per-game cap must hold
mod._V87_ST.clear()
mod._V87_REP.update({"placed": 0, "aborts": 0, "fires": 0})
for i in range(2000):
    mod._v87_place(_act([["PASS"], ["PASS"]]), _obs(300, _grid(2), {"SHEEP": 3}, [[4, 5], [0, 0]]))
assert mod._V87_REP["fires"] <= mod._V87_MAX_PER_GAME, \
    "attempt cap breached: %s" % mod._V87_REP
print("Unit checks passed (thresholds + end-to-end PICKUP->PLACE + cap).")

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10
print("Smoke passed (10-step self-play + all entrypoints).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
with tarfile.open(TAR) as tar:
    names = tar.getnames()
    assert names == ["main.py"], "tar contents: %s" % names
    assert tar.extractfile("main.py").read() == open(OUT, "rb").read(), "stale archive"
print("OK {} ({:,} bytes) contents={}".format(TAR, os.path.getsize(TAR), names))
