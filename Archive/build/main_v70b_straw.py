"""v70b NEWARCH prototype -- clean-sheet reactive + strawberry cash-crop track.

WHY (1300-Elo wall, STATE.md v67-v69 forensics):
- Incumbent = Stanislav 8C/4S 720-step compressed route + wrapper stack
  (weed repair, front-run, wheat guard, terminal stack, feed-skip, triage,
  sheep-sub). Wrappers add ~+$1k on crash boards; the structural gap vs
  sheep-heavy beaters (5-8C/9-12S) is ~$20-38k. Gap opens d15-20, wool
  pinned $190-250 while our milk crashes to $1.
- bench_newarch.py pins local crash seeds [3,5,6,7] and shows our edge
  shrinking on crash boards even vs weak opps. Incremental deltas cannot
  close a composition gap. Per user decision: full reactive rebuild,
  mirror-tie equity sacrificed for wins.

ARCHITECTURE (every decision from live obs, zero schedule bytes):
  Scout   d4-d10: opp herd (public tiles) + shops + milk/wool trend
          -> locked herd target (5C/8S crash-lean | 6C/6S | 9C/4S normal).
  Field   decentralized greedy per unit, priority:
          FEED survival > HARVEST ready > WATER unwatered > CARE >
          PLACE/PICKUP expansion chain > BUILD pasture > PLANT wheat >
          ferry to shed (DROP). Nearest-unclaimed-tile assignment.
  Crops   wheat-only MVP (feed source + crash-proof cash: log-glut 0.2).
          No fragile strawberry/melon until field engine proves out.
  Market  price-gated sells (wheat always ex feed reserve; milk>=40;
          wool>=120; fert>=60), feed-buffer wheat buys, fib-aware hires,
          land NE d6 / SW d10-12 gated on cash+need, terminal dump d29+.
  Labor   target hands = f(herd, crops) clamped, fib cost + cash floor.

CONSTRAINTS RESPECTED (engine kaggriculture.py + AGENTS.md):
- reward = final money only; shed worth $0 -> terminal liquidation.
- 10 market orders/turn; BUY fails on full shed (>=1.32.4) -> sells-first.
- 2 consecutive unfed/unwatered = escape/weed -> survival first.
- Shed cap 100, EOD discard -> keep buffer, never pin at cap.
- Locked tiles passable but not actionable.
- actTimeout 1s -> per-turn work is O(tiles + units), no search.

STATUS: MVP. Expected to trail v68b initially (Stan route is 60+ versions
optimized). Success criteria for proto: beats starter/random, feeds herd
without escapes on all seeds, shows herd adaptivity (different targets vs
different opps), money divergence day not worse than v68b's ~d21.
"""
import copy

TURNS_PER_DAY = 24
SHED_TILES = ((4, 4), (5, 4), (4, 5), (5, 5))
TERMINAL_STEP = 712

# Pasture build order: NW near shed first, then NE, then SW.
PASTURE_SPOTS = [(3, 4), (2, 4), (1, 4), (4, 3), (3, 3), (2, 3),
                 (1, 3), (4, 2), (3, 2), (2, 2), (6, 4), (7, 4),
                 (6, 3), (7, 3), (4, 6), (4, 7), (3, 6), (3, 7)]
WHEAT_SPOTS = [(x, y) for y in range(0, 3) for x in range(0, 5)]
# v70b: strawberry cash-crop zone in NE (x5-9, y0-2). No overlap with
# PASTURE_SPOTS (NE pastures are y3-4) or WHEAT_SPOTS (NW). Needs NE land.
STRAW_SPOTS = [(x, y) for y in range(0, 3) for x in range(5, 10)]
# Strawberry timing (engine CROPS): 10d grow, productions at planted+10..+16
# (q2d x4, 1 unit each, 2 if watered+fertilized that day, held cap 4 ->
# harvest every production), decay after. Full cycles need plant by ~d12.
STRAW_LAST_PLANT_DAY = 17
STRAW_SPEND_AGE = 19

_SEATS = {}


def _fresh():
    return {"last": -1, "target": None, "locked_day": -1}


def _g(o, k, d=None):
    if isinstance(o, dict):
        return o.get(k, d)
    return getattr(o, k, d)


def _step_of(obs):
    s = _g(obs, "step", None)
    if s is not None:
        try:
            return int(s)
        except Exception:
            pass
    try:
        return int(_g(obs, "day", 0) or 0) * TURNS_PER_DAY + int(_g(obs, "hour", 0) or 0)
    except Exception:
        return 0


def _seat(obs):
    try:
        return 1 if int(_g(obs, "player", 0) or 0) == 1 else 0
    except Exception:
        return 0


def _fib(n):
    a, b = 1, 1
    for _ in range(max(0, int(n))):
        a, b = b, a + b
    return a


def _manhattan(a, b):
    return abs(int(a[0]) - int(b[0])) + abs(int(a[1]) - int(b[1]))


def _step_toward(pos, tgt):
    dx, dy = int(tgt[0]) - int(pos[0]), int(tgt[1]) - int(pos[1])
    if dx:
        return ["EAST"] if dx > 0 else ["WEST"]
    if dy:
        return ["SOUTH"] if dy > 0 else ["NORTH"]
    return ["PASS"]


def _is_shed_adj(pos):
    try:
        return (int(pos[0]), int(pos[1])) in SHED_TILES
    except Exception:
        return False


def _tile_at(farm, x, y):
    try:
        return list(_g(farm, "tiles", []) or [])[int(y)][int(x)]
    except Exception:
        return "LOCKED"


def _n_quad_of(farm):
    try:
        return len(list(_g(farm, "unlocked_quadrants", []) or []))
    except Exception:
        return 1


def _unlocked(x, y, n_quad):
    # NW always; NE x>=5,y<5; SW x<5,y>=5; SE x>=5,y>=5. n_quad = len(unlocked).
    if x < 5 and y < 5:
        return True
    if n_quad >= 4:
        return True
    if n_quad == 3:
        return not (x >= 5 and y >= 5)  # SE is LAND_ORDER[2], bought last
    if n_quad == 2:
        return (x >= 5 and y < 5) or (x < 5 and y < 5)  # NE second (approx)
    return False


def _scan_farm(farm, day=None):
    """Live census: animals, plants, needs. Returns dict of lists of (x,y,tile)."""
    out = {"cows": [], "sheep": [], "unfed": [], "unfed_urgent": [],
           "wheat": [], "straw": [], "spent_straw": [], "unwatered": [],
           "unwatered_urgent": [], "harvest_animal": [], "harvest_crop": [],
           "uncared": [], "fert": [], "empty_pasture": [], "weeds": [],
           "empty": []}
    try:
        tiles = list(_g(farm, "tiles", []) or [])
    except Exception:
        return out
    for y, row in enumerate(tiles):
        for x, t in enumerate(row or []):
            if isinstance(t, dict):
                if "animal" in t:
                    a = t.get("animal")
                    if a == "COW":
                        out["cows"].append((x, y, t))
                    elif a == "SHEEP":
                        out["sheep"].append((x, y, t))
                    if not t.get("fed_today"):
                        out["unfed"].append((x, y, t))
                        if int(t.get("consecutive_unfed", 0) or 0) >= 1:
                            out["unfed_urgent"].append((x, y, t))
                    if int(t.get("yield_units", 0) or 0) > 0:
                        out["harvest_animal"].append((x, y, t))
                    if not t.get("cared_today"):
                        out["uncared"].append((x, y, t))
                    if t.get("fertilizer_available"):
                        out["fert"].append((x, y, t))
                elif t.get("kind") == "PASTURE" and "animal" not in t:
                    out["empty_pasture"].append((x, y, t))
                elif t.get("kind") == "PLANT":
                    if t.get("crop") == "WHEAT":
                        out["wheat"].append((x, y, t))
                    elif t.get("crop") == "STRAWBERRY":
                        out["straw"].append((x, y, t))
                        if day is not None:
                            try:
                                if day - int(t.get("planted_day", day) or day) >= STRAW_SPEND_AGE:
                                    out["spent_straw"].append((x, y, t))
                            except Exception:
                                pass
                    if not t.get("watered_today"):
                        out["unwatered"].append((x, y, t))
                        if int(t.get("consecutive_unwatered", 0) or 0) >= 1:
                            out["unwatered_urgent"].append((x, y, t))
                    if int(t.get("yield_units", 0) or 0) > 0:
                        out["harvest_crop"].append((x, y, t))
                elif t.get("kind") == "WEED":
                    out["weeds"].append((x, y, t))
            elif t is None:
                out["empty"].append((x, y, t))
    return out


def _opp_sheep_cows(obs, seat):
    try:
        farms = list(_g(obs, "farms", []) or [])
        of = farms[1 - seat] if (1 - seat) < len(farms) else {}
        c = s = 0
        for row in list(_g(of, "tiles", []) or []):
            for t in (row or []):
                if isinstance(t, dict) and "animal" in t:
                    if t.get("animal") == "SHEEP":
                        s += 1
                    elif t.get("animal") == "COW":
                        c += 1
        return c, s
    except Exception:
        return 0, 0


def _decide_target(st, obs, seat, cen, step):
    """Lock herd target in d6-d10 window from PRICE + shops (not opp heads).

    Lesson from v70 smoke (vs v68b seed 0): opp 11C/4S + our (5,8) put 12+
    sheep into a sq-glut wool market (T=105) -> wool $206->$1, shed pinned
    88/100, wheat income discarded, $3.6k game. Meanwhile milk (linear glut,
    stronger town drain) stayed $200+ all game with 16 cows producing.
    Opp heads are a weak signal (drain differs per product); live price +
    shop mix is the ground truth. Contrarian only as tiebreak.
    """
    day = step // TURNS_PER_DAY
    if st["target"] is not None and (day < 8 or day > 10):
        return st["target"]
    n_cow = len(cen["cows"])
    n_sheep = len(cen["sheep"])
    oc, os = _opp_sheep_cows(obs, seat)
    try:
        mkt = _g(obs, "market", {}) or {}
        pr = _g(mkt, "prices", {}) or {}
        milk_px = int(pr.get("MILK", 160) or 160)
        wool_px = int(pr.get("WOOL", 200) or 200)
        town = _g(obs, "town", {}) or {}
        shops = list(_g(town, "unlocked_shops", []) or [])
        yarn = sum(1 for sh in shops if str(sh).upper() == "YARN_STORE")
    except Exception:
        milk_px, wool_px, yarn = 160, 200, 0
    if day < 8:
        tgt = (7, 5)
    else:
        sheep_score = 3 * yarn + (2 if wool_px >= 180 else (-3 if wool_px < 100 else 0)) \
            - max(0, os - 4)
        cow_score = 1 + (2 if milk_px >= 180 else (-3 if milk_px < 100 else 0)) \
            - max(0, oc - 8) * 0.5
        if sheep_score >= cow_score + 2:
            tgt = (5, 8)
        elif cow_score >= sheep_score + 2:
            tgt = (9, 4)
        else:
            tgt = (7, 5)
    # Drain cap (irreversible commitment): sheep flood a sq-glut market with
    # weak town drain (v70b s0 vs pass: 5 sheep, no yarn, wool $206->$5).
    # Yarn stores are the only strong wool sink: cap sheep at 3+2*yarn.
    tgt = (tgt[0], min(tgt[1], max(3, 3 + 2 * yarn)))
    # Supply caps (endogenous prices): total herd sets the shared glut.
    # Milk T=122 linear-1.6 / wool T=105 sq-3.2 are thin; measured: 16 total
    # cows stable (milk $200+), 18 crashed milk to $1; 12 total sheep crashed
    # wool to $1. Cap our share so the COMBINED herd stays under the knee.
    tgt = (min(tgt[0], max(4, 15 - oc)), min(tgt[1], max(3, 9 - os)))
    # Don't shrink below what we already built.
    tgt = (max(tgt[0], n_cow), max(tgt[1], n_sheep))
    # Cap by buildable spots.
    cap = len(PASTURE_SPOTS)
    while tgt[0] + tgt[1] > cap:
        if tgt[1] > tgt[0]:
            tgt = (tgt[0], tgt[1] - 1)
        else:
            tgt = (tgt[0] - 1, tgt[1])
    st["target"] = tgt
    if 8 <= day <= 10:
        st["locked_day"] = day
    return tgt


def _straw_enabled(st, obs, step, money):
    """Hysteresis wave switch: plant a fragile (T=100 linear-1.6) cash crop
    only into strength. Latches per game in per-seat state."""
    day = step // TURNS_PER_DAY
    try:
        pr = _g(_g(obs, "market", {}) or {}, "prices", {}) or {}
        px = int(pr.get("STRAWBERRY", 120) or 0)
    except Exception:
        px = 120
    # Stateless plant switch (a latch here once cost a whole season: floor
    # interplay delayed seeds past the plant window). Tending existing
    # plants needs no switch (sunk cost); fert reserve keys off plants.
    on = (4 <= day <= 12) and px >= 90
    return on, px


def _unit_op(ui, pos, inv, farm, cen, priv, obs, step, claimed, tgt, straw=None):
    """Decide one unit's op. Pure function of live state + claimed set."""
    shed = _g(priv, "shed", {}) or {}
    n_quad = _n_quad_of(farm)
    day = step // TURNS_PER_DAY
    terminal = step >= TERMINAL_STEP

    def inv_qty(it):
        try:
            return max(0, int(_g(inv or {}, it, 0) or 0))
        except Exception:
            return 0

    def take_nearest(cands):
        best, bd = None, 10 ** 9
        for (x, y, _t) in cands:
            if (x, y) in claimed:
                continue
            d = _manhattan(pos, (x, y))
            if d < bd:
                best, bd = (x, y), d
        return best

    tile = _tile_at(farm, pos[0], pos[1]) if pos else "LOCKED"
    produce = sum(inv_qty(i) for i in ("MILK", "WOOL", "WHEAT", "FERTILIZER", "EGG"))
    try:
        shed_total = sum(int(v) for v in shed.values() if isinstance(v, (int, float)) and v > 0)
    except Exception:
        shed_total = 0
    FERT_CAP = 80  # stop collecting fertilizer when the shed fills: a $1-30
    # fert unit must never displace feed wheat or block harvest drop
    straw_on = bool((straw or {}).get("on"))  # v70b wave switch from agent()

    # 0. Terminal: ferry everything to shed.
    if terminal:
        if produce > 0:
            if _is_shed_adj(pos):
                return ["DROP"]
            return _step_toward(pos, (4, 4))
        # also harvest anything left then ferry
        dst = take_nearest(cen["harvest_animal"] + cen["harvest_crop"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["HARVEST"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)
        if not _is_shed_adj(pos):
            return _step_toward(pos, (4, 4))
        return ["PASS"]

    # 1. Act where we stand if useful (no movement cost).
    if isinstance(tile, dict):
        if "animal" in tile:
            if not tile.get("fed_today") and inv_qty("WHEAT") > 0:
                return ["FEED"]
            if int(tile.get("yield_units", 0) or 0) > 0 and produce < 20:
                return ["HARVEST"]
            if tile.get("fed_today") and not tile.get("cared_today"):
                return ["CARE"]
            if tile.get("fertilizer_available") and produce < 15 and shed_total < FERT_CAP:
                return ["COLLECT_FERTILIZER"]
        elif tile.get("kind") == "PLANT":
            if int(tile.get("yield_units", 0) or 0) > 0:
                # wheat: harvest once mature (planted+4d); ongoing n/a for wheat
                try:
                    age = day - int(tile.get("planted_day", day) or day)
                except Exception:
                    age = 99
                if age >= 4:
                    return ["HARVEST"]
            if tile.get("crop") == "STRAWBERRY":
                # v70b: spent plants (4 productions done) must be cleared;
                # producing plants get fert (1->2 on watered days).
                try:
                    age = day - int(tile.get("planted_day", day) or day)
                    covered = int(tile.get("fertilized_until_day", -1) or -1) >= day
                except Exception:
                    age, covered = 99, True
                if age >= STRAW_SPEND_AGE:
                    return ["DIG"]
                if 9 <= age <= 17 and not covered and inv_qty("FERTILIZER") > 0:
                    return ["FERTILIZE"]
            if not tile.get("watered_today"):
                return ["WATER"]
        elif tile.get("kind") == "WEED":
            if _unlocked(pos[0], pos[1], n_quad):
                return ["DIG"]

    # 2. Survival: feed unfed animals. Need wheat in hand first.
    if cen["unfed"]:
        if inv_qty("WHEAT") == 0:
            if int(_g(shed, "WHEAT", 0) or 0) > 0:
                if _is_shed_adj(pos):
                    return ["PICKUP", "WHEAT", min(8, int(_g(shed, "WHEAT", 0) or 0))]
                return _step_toward(pos, (4, 4))
            return ["PASS"]  # market buy in flight; don't wander
        cands = cen["unfed_urgent"] or cen["unfed"]
        dst = take_nearest(cands)
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["FEED"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)

    # 3b. Urgent water (one miss from weeds) beats harvest income.
    if cen["unwatered_urgent"]:
        dst = take_nearest(cen["unwatered_urgent"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["WATER"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)

    # v70b: fertilize producing strawberries (age 9-17, uncovered, x2).
    if inv_qty("FERTILIZER") > 0 and cen["straw"]:
        sc = []
        for (x, y, t) in cen["straw"]:
            if (x, y) in claimed:
                continue
            try:
                age = day - int(t.get("planted_day", day) or day)
                covered = int(t.get("fertilized_until_day", -1) or -1) >= day
            except Exception:
                continue
            if 9 <= age <= 17 and not covered:
                sc.append((x, y, t))
        if sc:
            dst = take_nearest(sc)
            if dst is not None:
                if tuple(pos) == tuple(dst):
                    claimed.add(tuple(dst))
                    return ["FERTILIZE"]
                claimed.add(tuple(dst))
                return _step_toward(pos, dst)

    # v70b: strawberry PLANTING outranks routine wheat/build (timed burst:
    # window closes d17; ~$1500/plant vs ~$150 wheat). Placed before harvest
    # so windowed work never starves behind the wheat rotation.
    if straw_on:
        try:
            sseeds = int(_g(_g(priv, "seeds", {}) or {}, "STRAWBERRY", 0) or 0)
        except Exception:
            sseeds = 0
        if sseeds > 0 and day <= STRAW_LAST_PLANT_DAY \
                and len(cen["straw"]) < len(STRAW_SPOTS):
            for (sx, sy) in STRAW_SPOTS:
                if (sx, sy) in claimed or not _unlocked(sx, sy, n_quad):
                    continue
                t = _tile_at(farm, sx, sy)
                if isinstance(t, dict) and t.get("kind") == "WEED":
                    if tuple(pos) == (sx, sy):
                        claimed.add((sx, sy))
                        return ["DIG"]
                    claimed.add((sx, sy))
                    return _step_toward(pos, (sx, sy))
                if isinstance(t, dict) and t.get("kind") == "PLANT" \
                        and t.get("crop") == "STRAWBERRY":
                    try:
                        sage = day - int(t.get("planted_day", day) or day)
                    except Exception:
                        sage = 0
                    if sage >= STRAW_SPEND_AGE:
                        if tuple(pos) == (sx, sy):
                            claimed.add((sx, sy))
                            return ["DIG"]
                        claimed.add((sx, sy))
                        return _step_toward(pos, (sx, sy))
                    continue
                if t is None:
                    if tuple(pos) == (sx, sy):
                        claimed.add((sx, sy))
                        return ["PLANT", "STRAWBERRY"]
                    claimed.add((sx, sy))
                    return _step_toward(pos, (sx, sy))

    # 3. Harvest ready (income + frees max_held cap).
    if produce < 18:
        dst = take_nearest(cen["harvest_animal"] + cen["harvest_crop"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["HARVEST"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)

    # 4. Water remaining unwatered wheat.
    if cen["unwatered"]:
        dst = take_nearest(cen["unwatered"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["WATER"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)

    # 5. Expansion chain: place carried animal > fetch from shed > build.
    if inv_qty("COW") > 0 or inv_qty("SHEEP") > 0:
        want = "COW" if inv_qty("COW") > 0 else "SHEEP"
        for (x, y, _t) in cen["empty_pasture"]:
            if (x, y) in claimed:
                continue
            if tuple(pos) == (x, y):
                claimed.add((x, y))
                return ["PLACE", want]
            claimed.add((x, y))
            return _step_toward(pos, (x, y))
        # no empty pasture: ferry animal back to shed
        if _is_shed_adj(pos):
            return ["DROP"]
        return _step_toward(pos, (4, 4))
    n_cow = len(cen["cows"])
    n_sheep = len(cen["sheep"])
    need_cow = max(0, tgt[0] - n_cow)
    need_sheep = max(0, tgt[1] - n_sheep)
    if (need_cow + need_sheep) > 0 and cen["empty_pasture"]:
        want = "SHEEP" if (need_sheep > 0 and (need_cow == 0 or n_sheep <= n_cow)) else "COW"
        if int(_g(shed, want, 0) or 0) > 0:
            if _is_shed_adj(pos):
                return ["PICKUP", want, 1]
            return _step_toward(pos, (4, 4))
    # build next pasture if herd not complete and spot free+unlocked.
    # Throttle (v70b: 9 pastures by d2 for 1 sheep ate the wheat-planting
    # labor): bootstrap 2, then only when no empty stands AND an animal
    # waits (or d6+, pre-building for the wave).
    n_past_built = len(cen["empty_pasture"]) + len(cen["cows"]) + len(cen["sheep"])
    try:
        shed_waiting = int(_g(shed, "COW", 0) or 0) + int(_g(shed, "SHEEP", 0) or 0)
    except Exception:
        shed_waiting = 0
    if (need_cow + need_sheep) > 0 and (n_past_built < 2 or (
            len(cen["empty_pasture"]) == 0 and (shed_waiting > 0 or day >= 6))):
        for (sx, sy) in PASTURE_SPOTS:
            t = _tile_at(farm, sx, sy)
            if t == "LOCKED" or not _unlocked(sx, sy, n_quad):
                continue
            if isinstance(t, dict) and t.get("kind") == "WEED":
                if tuple(pos) == (sx, sy):
                    return ["DIG"]
                return _step_toward(pos, (sx, sy))
            if t is None:
                if tuple(pos) == (sx, sy):
                    return ["BUILD_PASTURE"]
                return _step_toward(pos, (sx, sy))
            # occupied (pasture/animal/plant): keep scanning for a free spot
            continue

    # v70b: fert ferry for the strawberry window (demand ~5/day when on).
    if straw_on and inv_qty("FERTILIZER") == 0 \
            and int(_g(shed, "FERTILIZER", 0) or 0) > 8 and cen["straw"]:
        need_fert = False
        for (x, y, t) in cen["straw"]:
            try:
                age = day - int(t.get("planted_day", day) or day)
                covered = int(t.get("fertilized_until_day", -1) or -1) >= day
            except Exception:
                continue
            if 9 <= age <= 17 and not covered:
                need_fert = True
                break
        if need_fert:
            if _is_shed_adj(pos):
                return ["PICKUP", "FERTILIZER", 2]
            if _manhattan(pos, (4, 4)) <= 3:
                return _step_toward(pos, (4, 4))

    # 6. Plant wheat on free spots if seeds available.
    try:
        seeds = int(_g(_g(priv, "seeds", {}) or {}, "WHEAT", 0) or 0)
    except Exception:
        seeds = 0
    if seeds > 0 and len(cen["wheat"]) < len(WHEAT_SPOTS):
        for (sx, sy) in WHEAT_SPOTS:
            if not _unlocked(sx, sy, n_quad):
                continue
            t = _tile_at(farm, sx, sy)
            if isinstance(t, dict) and t.get("kind") == "WEED":
                if (sx, sy) in claimed:
                    continue
                if tuple(pos) == (sx, sy):
                    claimed.add((sx, sy))
                    return ["DIG"]
                claimed.add((sx, sy))
                return _step_toward(pos, (sx, sy))
            if t is None and (sx, sy) not in claimed:
                if tuple(pos) == (sx, sy):
                    claimed.add((sx, sy))
                    return ["PLANT", "WHEAT"]
                claimed.add((sx, sy))
                return _step_toward(pos, (sx, sy))

    # 7. Care / fertilizer with leftover labor.
    if cen["uncared"] and inv_qty("WHEAT") == 0:
        dst = take_nearest(cen["uncared"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["CARE"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)
    if cen["fert"] and produce < 12 and shed_total < FERT_CAP:
        dst = take_nearest(cen["fert"])
        if dst is not None:
            if tuple(pos) == tuple(dst):
                claimed.add(tuple(dst))
                return ["COLLECT_FERTILIZER"]
            claimed.add(tuple(dst))
            return _step_toward(pos, dst)

    # 8. Ferry produce to shed when carrying.
    if produce > 0:
        if _is_shed_adj(pos):
            return ["DROP"]
        # only ferry if worth the trip or near shed
        if produce >= 4 or _manhattan(pos, (4, 4)) <= 4:
            return _step_toward(pos, (4, 4))
    return ["PASS"]


def _market_orders(obs, farm, cen, priv, step, tgt, st=None):
    """10-slot market program from live state. Sells-first ordering."""
    orders = []
    try:
        money = float(_g(farm, "money", 0) or 0)
    except Exception:
        money = 0.0
    shed = dict(_g(priv, "shed", {}) or {})
    try:
        seeds = dict(_g(priv, "seeds", {}) or {})
    except Exception:
        seeds = {}
    try:
        mkt = _g(obs, "market", {}) or {}
        pr = _g(mkt, "prices", {}) or {}
        milk_px = int(pr.get("MILK", 160) or 0)
        wool_px = int(pr.get("WOOL", 200) or 0)
        wheat_px = int(pr.get("WHEAT", 25) or 0)
        fert_px = int(pr.get("FERTILIZER", 100) or 0)
        straw_px = int(pr.get("STRAWBERRY", 120) or 0)
    except Exception:
        milk_px, wool_px, wheat_px, fert_px = 160, 200, 25, 100
        straw_px = 120
    day = step // TURNS_PER_DAY
    terminal = step >= TERMINAL_STEP
    n_anim = len(cen["cows"]) + len(cen["sheep"])
    try:
        _farms = list(_g(obs, "farms", []) or [])
        _seat = 1 if int(_g(obs, "player", 0) or 0) == 1 else 0
        _of = _farms[1 - _seat] if (1 - _seat) < len(_farms) else {}
        oc = os = 0
        for _row in list(_g(_of, "tiles", []) or []):
            for _c in (_row or []):
                if isinstance(_c, dict) and "animal" in _c:
                    if _c.get("animal") == "COW":
                        oc += 1
                    elif _c.get("animal") == "SHEEP":
                        os += 1
    except Exception:
        oc = os = 0
    wheat = int(shed.get("WHEAT", 0) or 0)
    total_shed = sum(int(v) for v in shed.values() if isinstance(v, (int, float)) and v > 0)

    def push(o):
        if len(orders) < 10:
            orders.append(o)

    # floor: never spend below feed+hire buffer
    floor = 300.0 if day < 10 else 800.0

    if terminal:
        # dump everything sellable, fragile/high-value first
        for item in ("WOOL", "MILK", "STRAWBERRY", "MELON", "FERTILIZER",
                     "EGG", "TOMATO", "CARROT", "WHEAT"):
            q = int(shed.get(item, 0) or 0)
            if q > 0 and item != "WHEAT":
                push(["SELL", item, q])
        if wheat > 0:
            push(["SELL", "WHEAT", wheat])
        return orders[:10]

    # ---- sells: price-gated when comfortable, pressure dump when full ----
    # Crash-board lesson (vs v68b s0): gates that BLOCK selling into a
    # structural glut (wool $1) pin the shed (88/100), EOD discards the wheat
    # harvest, and income dies. A crashed unit sold for $1 beats a discarded
    # wheat unit at $0 pog. So: gates only below pressure line; above it,
    # sell surplus down to reserve regardless of price (value-first order).
    feed_need = max(0, n_anim * 2 - wheat)
    PRESSURE = 75
    milk = int(shed.get("MILK", 0) or 0)
    wool = int(shed.get("WOOL", 0) or 0)
    fert = int(shed.get("FERTILIZER", 0) or 0)
    straw = int(shed.get("STRAWBERRY", 0) or 0)
    # v70b: strawberry wave state (hysteresis) + fert reserve follows it.
    straw_on, _px = _straw_enabled(st, obs, step, money)
    # fert reserve follows REAL straw demand (plants standing), not the
    # switch: an enabled-but-landless wave must not lock F8 (~$500) all game.
    fres = 8 if (straw_on and len(cen["straw"]) > 0) else 2
    if total_shed >= PRESSURE:
        for item, qty, res in (("STRAWBERRY", straw, 1), ("FERTILIZER", fert, fres),
                               ("WOOL", wool, 1),
                               ("MILK", milk, 1), ("WHEAT", wheat, n_anim * 2 + 2)):
            if len(orders) >= 10:
                break
            if qty > res:
                push(["SELL", item, min(qty - res, 12)])
    else:
        # wheat: safe curve, sell surplus above feed buffer + 6
        if wheat > n_anim * 2 + 6:
            push(["SELL", "WHEAT", min(wheat - (n_anim * 2 + 2), 12)])
        # momentum: a fragile good (linear/sq glut) that is FALLING from a
        # high prints the crash coming -- sell big NOW; trickling 6/day into
        # a 237->1 slide (v70 s0) banks pennies. Gates only bind when flat.
        try:
            prev_milk = int((st or {}).get("prev_milk", milk_px) or milk_px)
            prev_wool = int((st or {}).get("prev_wool", wool_px) or wool_px)
        except Exception:
            prev_milk, prev_wool = milk_px, wool_px
        # momentum: dump-big only when the OPPONENT is the whale (their
        # flood will crash the price with or without us -- sell first).
        # When WE are the whale (vs pass/starter), big dumps self-crash a
        # thin market (v39 law); trickle instead.
        if milk >= 3:
            if milk_px >= 100 and prev_milk > milk_px and oc >= 6:
                push(["SELL", "MILK", min(milk - 1, 10)])
            elif milk_px >= 40:
                push(["SELL", "MILK", min(milk - 1, 6)])
        if wool >= 2:
            if wool_px >= 150 and prev_wool > wool_px and os >= 3:
                push(["SELL", "WOOL", min(wool - 1, 8)])
            elif wool_px >= 120:
                push(["SELL", "WOOL", min(wool - 1, 4)])
        if straw >= 2 and straw_px >= 100:
            push(["SELL", "STRAWBERRY", min(straw - 1, 4)])
        if fert > fres and fert_px >= 30:
            push(["SELL", "FERTILIZER", min(fert - fres, 4)])

    # ---- survival buys ----
    if n_anim > 0 and wheat < n_anim and money - 50 > floor and total_shed < 98:
        push(["BUY_PRODUCT", "WHEAT", min(12, max(4, n_anim * 2 - wheat))])
    # wheat seed trickle
    try:
        wseeds = int(seeds.get("WHEAT", 0) or 0)
    except Exception:
        wseeds = 0
    if wseeds < 6 and money - 60 > floor and total_shed < 98:
        push(["BUY_SEED", "WHEAT", min(6, 6 - wseeds)])
    # v70b: strawberry seeds in small batches ($100/u), only with NE land
    # in hand (else $300 sits dead while the plant window closes).
    nq = _n_quad_of(farm)
    try:
        sseeds = int(seeds.get("STRAWBERRY", 0) or 0)
    except Exception:
        sseeds = 0
    # Seeds: flat $600 gate (NOT the herd floor: floor jumps to $800 at d10
    # exactly when seeds must buy; a $300 seed batch returns ~$1500+).
    if straw_on and nq >= 2 and sseeds < 3 and money > 600 and total_shed < 98:
        push(["BUY_SEED", "STRAWBERRY", min(3, 3 - sseeds)])

    # ---- expansion buys (1 animal per turn max, pasture must exist) ----
    # Feed-base sequencing: no herd growth until the wheat base stands
    # (6+ plants) or day 12 -- a herd without home-grown feed buys $45+
    # wheat daily and the labor spiral kills planting (v70 s0: 12 animals,
    # 1 wheat plant, $540/day feed burn, $3k game).
    n_cow = len(cen["cows"])
    n_sheep = len(cen["sheep"])
    n_wheat = len(cen["wheat"])
    shed_cow = int(shed.get("COW", 0) or 0)
    shed_sheep = int(shed.get("SHEEP", 0) or 0)
    need_cow = max(0, tgt[0] - n_cow - shed_cow)
    need_sheep = max(0, tgt[1] - n_sheep - shed_sheep)
    has_empty = len(cen["empty_pasture"]) > 0
    feed_base_ok = (n_wheat >= 4) or (day >= 8)
    # starter herd: cash discipline for the NE-land rush (strawberries need
    # NE by ~d8). Pre-d5 cap total livestock at 2 (was 4: $2000 day-0
    # splurge starved land to d16, straw window closed, $300 seeds dead).
    pre5_cap = 2 if day < 5 else 4
    starter_cap_ok = (day >= 8) or (n_cow + n_sheep + shed_cow + shed_sheep < pre5_cap)
    if (need_cow + need_sheep) > 0 and day < 24 and (feed_base_ok or starter_cap_ok):
        want = "SHEEP" if (need_sheep > 0 and (need_cow == 0 or n_sheep <= n_cow)) else "COW"
        cost = 500 if want == "SHEEP" else 400
        # only buy when a pasture stands empty to receive the animal (build
        # first, buy second -- avoids cash trapped in shed livestock)
        if money - cost > floor and has_empty:
            push([ "BUY_ANIMAL", want, 1])

    # ---- land ----
    try:
        nq = _n_quad_of(farm)
    except Exception:
        nq = 1
    # NE land rush (strawberry field): flat $1500 trigger from d5 -- the
    # straw plant window (<=d17) closes before the floor-based gate fires.
    if nq == 1 and day >= 5 and money > 1500 and money - 1000 > 200:
        push(["BUY_LAND"])
    elif nq == 2 and day >= 9 and money - 2000 > floor + 800:
        push(["BUY_LAND"])

    # ---- hires (fib-aware, workload-driven) ----
    try:
        hires_today = int(_g(farm, "hires_today", 0) or 0)
    except Exception:
        hires_today = 0
    workload = n_anim + len(cen["wheat"]) // 3 + (4 if (need_cow + need_sheep) > 0 else 0)
    # Labor: ~12 effective ops/hand/day vs daily need ≈ 2n feeds/cares +
    # wheat waters + harvests + ferry ≈ 3.5n + wheat. v70 s0: 13 idle hands
    # burned $300+/day fib; and a hard floor froze ALL hiring (h0 days) in
    # the death spiral. Fix: cheap core crew (first 6) nearly guaranteed,
    # scale crew with herd, cap 10.
    want_hands = max(4, min(12, 2 + (n_anim + 1) // 2
                             + (len(cen["wheat"]) + len(cen["straw"])) // 5))
    try:
        live_hands = len(list(_g(farm, "hands", []) or []))
    except Exception:
        live_hands = 0
    if day == 0:
        want_hands = max(want_hands, 4)
    while live_hands + sum(1 for o in orders if o and o[0] == "HIRE") < want_hands:
        have = sum(1 for o in orders if o and o[0] == "HIRE")
        nxt = _fib(hires_today + have)
        # core crew (first 6 hires: $1,1,2,3,5,8) hires unless broke; the
        # cash floor only gates the expensive tail (prevents h0 spirals).
        need = nxt + (50 if have < 6 else floor)
        if money - need < 0:
            break
        if len(orders) >= 10:
            break
        # sells must commit before hires/buys (full-shed semantics) -> hires
        # appended after sells; buys already after sells. Reorder at end.
        push(["HIRE"])

    # sells-first final ordering: SELL > BUY_* > HIRE > BUY_LAND
    rank = {"SELL": 0, "BUY_PRODUCT": 1, "BUY_SEED": 1, "BUY_ANIMAL": 2,
            "HIRE": 3, "BUY_LAND": 4}
    orders.sort(key=lambda o: rank.get(o[0] if o else "", 9))
    return orders[:10]


def agent(obs):
    try:
        step = _step_of(obs)
        seat = _seat(obs)
        st = _SEATS.get(seat)
        if st is None or step < st.get("last", -1) or step == 0:
            st = _fresh()
            _SEATS[seat] = st
        st["last"] = step
        try:
            farms = list(_g(obs, "farms", []) or [])
            farm = farms[seat] if seat < len(farms) else {}
        except Exception:
            farm = {}
        priv = _g(obs, "private", {}) or {}
        cen = _scan_farm(farm, step // TURNS_PER_DAY)
        tgt = _decide_target(st, obs, seat, cen, step)

        market = _market_orders(obs, farm, cen, priv, step, tgt, st)
        try:
            _mkt = _g(obs, "market", {}) or {}
            _pr = _g(_mkt, "prices", {}) or {}
            if _pr.get("MILK") is not None:
                st["prev_milk"] = int(_pr.get("MILK") or 0)
            if _pr.get("WOOL") is not None:
                st["prev_wool"] = int(_pr.get("WOOL") or 0)
        except Exception:
            pass

        try:
            units = [_g(farm, "farmer", [4, 4])] + list(_g(farm, "hands", []) or [])
        except Exception:
            units = [[4, 4]]
        try:
            invs = list(_g(priv, "inventories", {}) or []) or [{}]
        except Exception:
            invs = [{}]
        claimed = set()
        ops = []
        try:
            _money = float(_g(farm, "money", 0) or 0)
        except Exception:
            _money = 0.0
        _son, _spx = _straw_enabled(st, obs, step, _money)
        straw_ctx = {"on": _son, "px": _spx}
        for ui, pos in enumerate(units):
            try:
                p = [int(pos[0]), int(pos[1])]
            except Exception:
                p = [4, 4]
            inv = invs[ui] if ui < len(invs) else {}
            ops.append(_unit_op(ui, p, inv, farm, cen, priv, obs, step, claimed, tgt, straw_ctx))
        action = {"farmer": ops[0] if ops else ["PASS"],
                  "hands": ops[1:],
                  "market": market}
        # align hands length to live count
        try:
            nh = len(list(_g(farm, "hands", []) or []))
            h = list(action.get("hands") or [])
            if len(h) < nh:
                h += [["PASS"]] * (nh - len(h))
            action["hands"] = h[:nh]
        except Exception:
            pass
        return action
    except Exception:
        try:
            farms = list(_g(obs, "farms", []) or [])
            seat = _seat(obs)
            farm = farms[seat] if seat < len(farms) else {}
            nh = len(list(_g(farm, "hands", []) or []))
        except Exception:
            nh = 0
        return {"farmer": ["PASS"], "hands": [["PASS"]] * nh, "market": []}
