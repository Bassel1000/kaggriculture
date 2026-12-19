"""Build v54: Stanislav 11C/4S high-capacity economic core + adaptive race-market controller + continuous clone detection + revenue slot ranking + debt tracking + dynamic reservation pricing + safe endgame liquidation."""
import os, re, base64, zlib, json, tarfile, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sched_path = os.path.join(ROOT, "rivals", "schedules", "stanislav_cow.json")
stan_sched = json.load(open(sched_path, encoding="utf-8"))
assert len(stan_sched) == 720

raw = json.dumps(stan_sched, separators=(",", ":")).encode("utf-8")
b85 = base64.b85encode(zlib.compress(raw, 9)).decode("ascii")
print(f"Compressed Stanislav 11C/4S schedule b85 length: {len(b85)}")

WRAPPER = '''"""v54 High-Yield Market Agent — Stanislav 11C/4S economic engine + dynamic race-market controller + continuous clone detection + revenue slot ranking + front-run debt tracking + safe endgame liquidation."""
import base64, copy, json, math, zlib

_SCHED_B85 = "@@SCHED@@"
_SCHED = json.loads(zlib.decompress(base64.b85decode(_SCHED_B85)).decode())
HINGE_GAIN = 8.0
PREMIUM = ("MELON", "STRAWBERRY", "MILK", "WOOL")
DAY_CAP = {"MILK": 16, "STRAWBERRY": 22, "MELON": 12, "WOOL": 18, "FERTILIZER": 16}
FORCED_CAP = {"MILK": 4, "STRAWBERRY": 6, "MELON": 8, "WOOL": 10, "EGG": 16, "FERTILIZER": 30, "TOMATO": 10, "CARROT": 10}
PRESS = 95
FRONT_H = 1
BASE_P = {"MELON": 250, "STRAWBERRY": 120, "MILK": 160, "WOOL": 200}
GLUT = {"MELON": 3.5, "STRAWBERRY": 2.0, "MILK": 2.0, "WOOL": 3.2}

class SL:
    I0 = 10000; FLOOR = 1
    MP = {
        "WHEAT": {"base": 25, "T": 400, "below": "sqrt", "bt": 0.80, "above": "log", "at": 0.20},
        "CARROT": {"base": 35, "T": 450, "below": "hinge", "bt": 1.00, "above": "sqrt", "at": 0.70},
        "TOMATO": {"base": 60, "T": 200, "below": "hinge", "bt": 0.40, "above": "sqrt", "at": 0.60},
        "STRAWBERRY": {"base": 120, "T": 100, "below": "sqrt", "bt": 0.70, "above": "linear", "at": 1.60},
        "MELON": {"base": 250, "T": 300, "below": "log", "bt": 0.20, "above": "sq", "at": 3.60},
        "EGG": {"base": 50, "T": 332, "below": "hinge", "bt": 0.40, "above": "log", "at": 0.20},
        "MILK": {"base": 160, "T": 122, "below": "sqrt", "bt": 0.60, "above": "linear", "at": 1.60},
        "WOOL": {"base": 200, "T": 105, "below": "log", "bt": 0.20, "above": "sq", "at": 3.20},
        "FERTILIZER": {"base": 100, "T": 200, "below": "linear", "bt": 0.40, "above": "linear", "at": 0.40}
    }
    SHOP = {
        "BAKERY": ("EGG", "WHEAT"),
        "PIZZA_SHOP": ("MILK", "TOMATO", "WHEAT"),
        "BRUNCH_SPOT": ("EGG", "WHEAT", "STRAWBERRY"),
        "YARN_STORE": ("WOOL",),
        "ICE_CREAM_SHOP": ("STRAWBERRY", "MILK", "WHEAT"),
        "PET_CAFE": ("CARROT",),
        "SMOOTHIE_SHOP": ("STRAWBERRY", "MILK"),
        "FARMERS_MARKET": ("WHEAT", "CARROT", "TOMATO", "STRAWBERRY")
    }
    CENTER = tuple(k for k in MP if k != "FERTILIZER")
    SELLABLE = ("STRAWBERRY", "MELON", "MILK", "WOOL", "EGG", "TOMATO", "CARROT", "WHEAT", "FERTILIZER")

    @classmethod
    def shape(cls, f, x, T=None):
        x = max(0.0, float(x))
        if f == "linear": return x
        if f == "sq": return x * x
        if f == "sqrt": return math.sqrt(x)
        if f == "log": return math.log(1.0 + x)
        if f == "log10": return math.log10(1.0 + x)
        if f == "hinge":
            if not T or T <= 0: return x
            u = x / float(T)
            return u + HINGE_GAIN * max(0.0, u - 1.0) ** 2
        return x

    @classmethod
    def price(cls, it, inv):
        if it not in cls.MP: return 1
        p = cls.MP[it]; base = p["base"]; T = p["T"]
        if inv < cls.I0:
            f = p["below"]; amp = p["bt"] * base / max(1e-9, cls.shape(f, T, T))
            v = base + amp * cls.shape(f, cls.I0 - inv, T)
        else:
            f = p["above"]; amp = p["at"] * base / max(1e-9, cls.shape(f, T, T))
            v = base - amp * cls.shape(f, inv - cls.I0, T)
        return max(1, int(round(v)))

    @classmethod
    def drain(cls, it, step, shops, shop_interval=4, center_interval=24):
        if it == "FERTILIZER": return 0.0
        unlocked = set(shops or [])
        live = 0; pend = []
        for n, prods in cls.SHOP.items():
            if it not in prods: continue
            w = 2 if len(prods) == 1 else 1
            if n in unlocked: live += w
            else: pend.append(w)
        pend_sum = sum(pend); n_locked = len(cls.SHOP) - len(unlocked); total = 0.0
        is_center = it in cls.CENTER
        for s in range(step, 720):
            d = s // 24
            if s % shop_interval == 0:
                total += live
                if pend_sum and n_locked > 0:
                    exp = min(n_locked, max(0, d // 3 + 1 - len(unlocked)))
                    total += pend_sum * (exp / n_locked)
            if is_center and s % center_interval == 0:
                if center_interval >= 24: total += 1
                else: total += 4 if d >= 20 else (2 if d >= 10 else 1)
        return total

    @staticmethod
    def parse(obs):
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        step = int(obs.get("step", obs.get("day", 0) * 24 + obs.get("hour", 0)) or 0)
        farms = obs.get("farms", []) or []
        farm = farms[seat] if seat < len(farms) else {}
        opp = farms[1 - seat] if 1 - seat < len(farms) else {}
        priv = obs.get("private", {}) or {}
        market = obs.get("market", {}) or {}
        town = obs.get("town", {}) or {}
        return {
            "seat": seat,
            "step": step,
            "farm": farm,
            "opp": opp,
            "shed": priv.get("shed", {}) or {},
            "seeds": priv.get("seeds", {}) or {},
            "invs": priv.get("inventories", []) or [],
            "inv": market.get("inventory", {}) or {},
            "prices": market.get("prices", {}) or {},
            "shops": town.get("unlocked_shops", []) or [],
            "day": int(obs.get("day", step // 24) or 0)
        }

def cnt(farm, kind, name):
    c = 0
    for row in farm.get("tiles", []) or []:
        for t in row or []:
            if not isinstance(t, dict): continue
            if kind == "animal":
                a = t.get("animal")
                if a and (name is None or a == name): c += 1
            elif t.get("kind") == "PLANT" and t.get("crop") == name: c += 1
    return c

def osc(s, it):
    d = SUPPLY.get(it)
    if not d: return 1.0
    k, n = d
    mine = cnt(s["farm"], k, n); theirs = cnt(s["opp"], k, n)
    if mine <= 0: return 1.0 if theirs > 0 else 0.0
    return max(0.0, min(2.0, theirs / float(mine)))

SUPPLY = {
    "MILK": ("animal", "COW"),
    "WOOL": ("animal", "SHEEP"),
    "EGG": ("animal", "GOOSE"),
    "FERTILIZER": ("animal", None),
    "STRAWBERRY": ("crop", "STRAWBERRY"),
    "MELON": ("crop", "MELON"),
    "WHEAT": ("crop", "WHEAT"),
    "CARROT": ("crop", "CARROT"),
    "TOMATO": ("crop", "TOMATO")
}

def pub_sig(farm):
    counts = {k: 0 for k in ("COW", "SHEEP", "GOOSE", "WHEAT", "CARROT", "TOMATO", "STRAWBERRY", "MELON", "PASTURE", "COOP", "WEED")}
    for row in farm.get("tiles", []) or []:
        for t in row or []:
            if not isinstance(t, dict): continue
            for kk in ("animal", "crop", "kind"):
                v = t.get(kk)
                if v in counts:
                    counts[v] += 1
                    break
    hands_n = len(farm.get("hands", []) or [])
    quads = tuple(sorted(farm.get("unlocked_quadrants", []) or []))
    counts_tuple = tuple(counts[k] for k in sorted(counts))
    return (hands_n, quads, counts_tuple)

def sig_dist(a, b):
    return abs(a[0] - b[0]) + 3 * abs(len(a[1]) - len(b[1])) + sum(abs(x - y) for x, y in zip(a[2], b[2]))

class SeatState:
    def __init__(self):
        self.clone_conf = 0
        self.last_step = -1
        self.day = -1
        self.sold_today = {}
        self.weed_pending = {}
        self.wl_step = -1
        self.wl_day = -1
        self.advanced_debt = {}

_STATES = {0: SeatState(), 1: SeatState()}

def get_seat_state(seat, step):
    st = _STATES[seat]
    if step == 0 or step <= st.last_step:
        st = SeatState()
        _STATES[seat] = st
    st.last_step = step
    return st

def upd_clone(obs, step, seat, st):
    if step not in (4, 12, 24) and not (step >= 24 and step % 8 == 0): return
    farms = obs.get("farms", []) or []
    if len(farms) < 2: return
    dist = sig_dist(pub_sig(farms[seat]), pub_sig(farms[1 - seat]))
    if dist == 0:
        st.clone_conf = min(8, st.clone_conf + 2)
    elif dist <= 1:
        st.clone_conf = min(8, st.clone_conf + 1)
    elif dist <= 3:
        st.clone_conf = max(0, st.clone_conf - 1)
    else:
        st.clone_conf = max(0, st.clone_conf - 2)

def bump_day(st, day):
    if day != st.day:
        st.sold_today = {}
        st.day = day

def room(it, st, already=None):
    cap = DAY_CAP.get(it)
    if cap is None: return 10**9
    used = int(st.sold_today.get(it, 0) or 0) + int((already or {}).get(it, 0) or 0)
    return max(0, cap - used)

def note_orders(orders, st):
    for o in orders:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL":
            it = o[1]; qty = max(0, int(o[2] or 0))
            st.sold_today[it] = st.sold_today.get(it, 0) + qty

def order_revenue(o, inv):
    if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL"): return -1.0
    it = o[1]; qty = int(o[2] or 0)
    if qty <= 0 or it not in SL.MP: return -1.0
    cur = int(inv.get(it, SL.I0) or SL.I0)
    return sum(SL.price(it, cur + i) for i in range(qty))

def need_cash(orders, prices):
    seeds = {"WHEAT": 10, "CARROT": 20, "TOMATO": 50, "STRAWBERRY": 100, "MELON": 80}
    animals = {"GOOSE": 300, "COW": 400, "SHEEP": 500}
    tot = 0
    for o in orders:
        if not isinstance(o, list) or not o: continue
        if o[0] == "BUY_SEED" and len(o) >= 3: tot += seeds.get(o[1], 0) * int(o[2] or 0)
        elif o[0] == "BUY_ANIMAL" and len(o) >= 3: tot += animals.get(o[1], 0) * int(o[2] or 0)
        elif o[0] == "BUY_PRODUCT" and len(o) >= 3: tot += int(prices.get(o[1], 50) or 50) * int(o[2] or 0)
        elif o[0] == "BUY_LAND": tot += 4000
    return tot

def already_map(orders):
    d = {}
    for o in orders:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL":
            d[o[1]] = d.get(o[1], 0) + max(0, int(o[2] or 0))
    return d

def compute_reservation(it, s, shop_interval, center_interval):
    base = SL.MP[it]["base"]
    frac = 0.45 if it in ("MILK", "STRAWBERRY") else 0.40
    step = s["step"]
    if step >= 576:
        frac *= max(0.0, (716 - step) / max(1, 716 - 576))
    drain = SL.drain(it, step, s["shops"], shop_interval=shop_interval, center_interval=center_interval)
    held = int(s["shed"].get(it, 0) or 0)
    stand = 0
    if it in ("MILK", "WOOL", "EGG"):
        a = "COW" if it == "MILK" else ("SHEEP" if it == "WOOL" else "GOOSE")
        stand = cnt(s["farm"], "animal", a) * 5
    elif it in ("STRAWBERRY", "MELON"):
        stand = cnt(s["farm"], "crop", it) * 2
    ahead = (held + stand) * (1.0 + osc(s, it))
    if ahead > 0:
        frac *= min(1.0, drain / max(1.0, ahead))
    return max(base * 0.85, base * frac)

def extra_sells(s, slots, short, shop_interval, center_interval, already, st):
    if slots <= 0: return []
    shed = s["shed"]; inv = s["inv"]
    load = sum(max(0, int(v or 0)) for v in shed.values() if isinstance(v, (int, float)))
    forced = load >= PRESS or short > 0
    need = max(0, load - PRESS + 1) if load >= PRESS else (8 if short > 0 else 0)

    items = ("FERTILIZER", "EGG", "CARROT", "TOMATO", "WOOL", "MELON", "STRAWBERRY", "MILK") if forced else list(SL.SELLABLE)

    cands = []
    for it in items:
        if it == "WHEAT": continue
        held = int(shed.get(it, 0) or 0)
        avail = max(0, held - int(already.get(it, 0) or 0))
        if avail <= 0: continue
        cap_left = room(it, st, already)
        if it in DAY_CAP: avail = min(avail, cap_left)
        if it in FORCED_CAP and forced: avail = min(avail, FORCED_CAP[it])
        if avail <= 0: continue
        cur = int(inv.get(it, SL.I0) or SL.I0)

        if not forced and it in PREMIUM and SL.price(it, cur) < 0.85 * SL.MP[it]["base"]:
            continue

        if forced:
            n = avail
            if need > 0: n = min(n, need)
        else:
            if it not in PREMIUM and it != "FERTILIZER": continue
            if it == "FERTILIZER":
                p = SL.price("FERTILIZER", cur)
                if p < 65 or held < 4: continue
                n = min(avail, 3)
            else:
                drain = SL.drain(it, s["step"], s["shops"], shop_interval=shop_interval, center_interval=center_interval)
                stand = 0
                if it in ("MILK", "WOOL", "EGG"):
                    a = "COW" if it == "MILK" else ("SHEEP" if it == "WOOL" else "GOOSE")
                    stand = cnt(s["farm"], "animal", a) * 5
                elif it in ("STRAWBERRY", "MELON"):
                    stand = cnt(s["farm"], "crop", it) * 2
                ahead = (held + stand) * (1.0 + osc(s, it))
                if ahead > 0 and drain / max(1.0, ahead) >= 1.0: continue
                R = compute_reservation(it, s, shop_interval, center_interval)
                n = 0
                while n < avail and SL.price(it, cur + n) >= R:
                    n += 1
        if n > 0:
            cands.append((order_revenue(["SELL", it, n], inv), it, n))
            if forced and need > 0:
                need = max(0, need - n)
    cands.sort(reverse=True)
    return [["SELL", it, q] for _, it, q in cands[:slots]]

def front_run(action, s, step, seat, st):
    if st.clone_conf < 2: return
    orders = list(action.get("market") or [])
    if len(orders) >= 10: return
    already = already_map(orders)
    planned = {}
    h = 2 if st.clone_conf >= 4 else FRONT_H
    end = min(len(_SCHED), step + h + 1)
    for fs in range(step + 1, end):
        dist = fs - step
        for o in (_SCHED[fs].get("market") or []):
            if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL" and o[1] in PREMIUM): continue
            it = o[1]; qty = max(0, int(o[2] or 0))
            if it not in planned: planned[it] = [dist, qty]
            else: planned[it][1] += qty
    choices = []
    for it, (dist, qty) in planned.items():
        avail = max(0, int(s["shed"].get(it, 0) or 0) - already.get(it, 0))
        qty = min(avail, qty, room(it, st, already))
        if qty <= 0: continue
        if SL.price(it, int(s["inv"].get(it, SL.I0) or SL.I0)) <= 2: continue
        price = float(s["prices"].get(it, BASE_P[it]) or 0)
        prio = price * qty * GLUT[it] + (h + 1 - dist) * BASE_P[it]
        choices.append((prio, it, qty))
    if choices:
        _, it, qty = max(choices)
        orders.append(["SELL", it, qty])
        action["market"] = orders[:10]
        st.advanced_debt[it] = st.advanced_debt.get(it, 0) + qty

def promote_premiums(action, s):
    mkt = [o for o in (action.get("market") or []) if isinstance(o, list) and o]
    if not mkt: return
    inv = s["inv"]
    prom = [o for o in mkt if o[0] == "SELL" and o[1] in PREMIUM]
    rest = [o for o in mkt if not (o[0] == "SELL" and o[1] in PREMIUM)]
    if len(prom) <= 1:
        action["market"] = mkt[:10]
        return
    prom.sort(key=lambda o: -order_revenue(o, inv))
    action["market"] = (prom + rest)[:10]

def wheat_guard(action, s):
    tot = sum(max(0, int(v or 0)) for v in s["shed"].values() if isinstance(v, (int, float)))
    if tot < PRESS: return
    mkt = [o for o in (action.get("market") or []) if isinstance(o, list) and o]
    buys = [o for o in mkt if o[0] in ("BUY_PRODUCT", "BUY_SEED")]
    if not buys: return
    sells = [o for o in mkt if o[0] == "SELL"]
    if not sells: return
    others = [o for o in mkt if o[0] != "SELL" and o not in buys]
    action["market"] = (sells + others + buys)[:10]

def dump_endgame(action, s, st):
    if st.clone_conf >= 2 or s["step"] < 716: return
    shed = s["shed"]; inv = s["inv"]
    rows = []
    for it in PREMIUM + ("EGG", "TOMATO", "CARROT", "FERTILIZER"):
        held = int(shed.get(it, 0) or 0)
        if held <= 0: continue
        rows.append((order_revenue(["SELL", it, held], inv), it, held))
    if not rows: return
    rows.sort(reverse=True)
    action["market"] = [["SELL", it, q] for _, it, q in rows[:10]]

def get_step(obs):
    raw = obs.get("step", None)
    if raw is not None: return int(raw or 0), False
    return int(obs.get("day", 0) * 24 + obs.get("hour", 0)), True

def get_config_intervals(config):
    shop = 4; center = 24
    if config is not None:
        try:
            if isinstance(config, dict):
                if "townShopSellInterval" in config: shop = int(config["townShopSellInterval"])
                if "townCenterSellInterval" in config: center = int(config["townCenterSellInterval"])
            else:
                if hasattr(config, "townShopSellInterval"): shop = int(getattr(config, "townShopSellInterval"))
                if hasattr(config, "townCenterSellInterval"): center = int(getattr(config, "townCenterSellInterval"))
                try:
                    v = config.get("townShopSellInterval", None)
                    if v is not None: shop = int(v)
                except: pass
                try:
                    v = config.get("townCenterSellInterval", None)
                    if v is not None: center = int(v)
                except: pass
        except: pass
    return shop, center

def align(base, n):
    hands = list(base.get("hands") or [])
    if len(hands) < n: hands += [["PASS"]] * (n - len(hands))
    base["hands"] = hands[:n]
    return base

def weed_repair(obs, action, step, seat, st):
    day = int(obs.get("day", step // 24) or 0)
    if step == 0 or step <= st.wl_step or day != st.wl_day:
        st.weed_pending = {}
    st.wl_step = step; st.wl_day = day
    farm = (obs.get("farms", []) or [{}])[seat]
    tiles = farm.get("tiles", []) or []
    pos = [farm.get("farmer", [0, 0]), *list(farm.get("hands", []) or [])]
    ops = [action.get("farmer") or ["PASS"], *(action.get("hands") or [])]
    orig = len(ops)
    ops.extend([["PASS"]] * max(0, len(pos) - len(ops)))
    for ai, p in enumerate(pos):
        sched = ops[ai] if isinstance(ops[ai], list) and ops[ai] else ["PASS"]
        pend = st.weed_pending.get(ai)
        if pend:
            ops[ai] = pend.pop(0)
            if sched[0] != "PASS": pend.append(sched)
            if pend: st.weed_pending[ai] = pend
            else: st.weed_pending.pop(ai, None)
            continue
        if sched[0] in {"BUILD_PASTURE", "BUILD_COOP", "PLANT", "PLACE"}:
            try:
                x, y = int(p[0]), int(p[1])
                tile = tiles[y][x]
                is_weed = isinstance(tile, dict) and tile.get("kind") == "WEED"
            except: is_weed = False
            if is_weed:
                ops[ai] = ["DIG"]
                st.weed_pending[ai] = [sched]
    keep = max(orig, len(pos))
    action["farmer"] = ops[0]; action["hands"] = ops[1:keep]
    return action

def agent(obs, config=None):
    try:
        step, server = get_step(obs)
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        st = get_seat_state(seat, step)
        upd_clone(obs, step, seat, st)
        shop_interval, center_interval = get_config_intervals(config)
        s = SL.parse(obs)
        bump_day(st, s["day"])

        idx = min(step + 1 if server else step, len(_SCHED) - 1)
        base = copy.deepcopy(_SCHED[idx] or {})
        if server and step == 0:
            opening = _SCHED[0] or {}
            merged = [list(o) for o in (opening.get("market") or [])]
            for o in (base.get("market") or []):
                if len(merged) >= 10: break
                merged.append(list(o))
            base["market"] = merged[:10]

        farm = s["farm"]; n = len(farm.get("hands", []) or [])
        base = align(base, n)
        base = weed_repair(obs, base, step, seat, st)
        base = align(base, n)

        # Apply debt deduction to scheduled market sells
        scheduled_mkt = list(base.get("market") or [])
        filtered_mkt = []
        for o in scheduled_mkt:
            if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL"):
                filtered_mkt.append(o)
                continue
            it = o[1]; qty = max(0, int(o[2] or 0))
            if it in st.advanced_debt and st.advanced_debt[it] > 0:
                deduct = min(qty, st.advanced_debt[it])
                qty -= deduct
                st.advanced_debt[it] -= deduct
                o[2] = qty
            if qty > 0:
                filtered_mkt.append(o)
        base["market"] = filtered_mkt

        wheat_guard(base, s)
        dump_endgame(base, s, st)

        if s["step"] < 716:
            front_run(base, s, step, seat, st)
            mkt = list(base.get("market") or [])
            already = already_map(mkt)
            buys = [o for o in mkt if isinstance(o, list) and o and o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND", "BUY_PRODUCT")]
            short = max(0, need_cash(buys, s["prices"]) - float(farm.get("money", 0) or 0))
            extra = extra_sells(s, 10 - len(mkt), short, shop_interval, center_interval, already, st)
            base["market"] = (mkt + extra)[:10]
            promote_premiums(base, s)

        note_orders(base.get("market") or [], st)
        return {
            "farmer": list(base.get("farmer") or ["PASS"]),
            "hands": [list(h or ["PASS"]) for h in (base.get("hands") or [])],
            "market": [list(o) for o in (base.get("market") or [])][:10]
        }
    except Exception:
        try:
            seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
            farm = (obs.get("farms", []) or [{}])[seat]
            n = len(farm.get("hands", []) or [])
            return {"farmer": ["PASS"], "hands": [["PASS"]] * n, "market": []}
        except:
            return {"farmer": ["PASS"], "hands": [], "market": []}

def kaggle_submission_agent(obs, config=None):
    return agent(obs, config)
'''

out = WRAPPER.replace("@@SCHED@@", b85)
main_v54_path = os.path.join(ROOT, "build", "main_v54.py")
main_path = os.path.join(ROOT, "build", "main.py")

open(main_v54_path, "w", encoding="utf-8").write(out)
open(main_path, "w", encoding="utf-8").write(out)
compile(out, main_path, "exec")
print(f"wrote build/main_v54.py and build/main.py ({len(out)} chars)")

tar_path = os.path.join(ROOT, "build", "submission_v54.tar.gz")
with tarfile.open(tar_path, "w:gz") as tar:
    tar.add(main_v54_path, arcname="main.py")
tar_size = os.path.getsize(tar_path)
tar_sha = hashlib.sha256(open(tar_path, "rb").read()).hexdigest()
print(f"packaged {tar_path}: {tar_size:,} bytes, sha256: {tar_sha[:16]}")
