"""Forensics for v86 live losses: money-gap localization + herd/sell/expansion trace.

Localizes WHERE the gap opens (day buckets of money delta), then zooms
mechanism: herd counts, shed contents, requested SELL revenue vs executed
(price*min(qty, inventory)), v85 expansion fires, tomato/fert terminal.

Usage:
  python scripts/forensic_v86_losses.py [episode_id ...]
  python scripts/forensic_v86_losses.py --dir rivals/replays_v86
"""
import glob
import json
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ANIMALS = ("COW", "SHEEP", "GOOSE")
GOODS = ("WHEAT", "FERTILIZER", "MILK", "EGG", "WOOL", "STRAWBERRY", "MELON",
         "CARROT", "TOMATO", "STRAW", "CORN", "SUGARCANE")


def _load(obs):
    return json.loads(obs) if isinstance(obs, str) else obs


def _f(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def _team_index(info):
    names = info.get("TeamNames") or []
    for i, n in enumerate(names):
        if "v86" in str(n) or "space" in str(n).lower() or "bunny" in str(n).lower():
            return i
    return 0


def _herd(farm):
    out = defaultdict(int)
    for row in (farm or {}).get("tiles") or []:
        for t in row or []:
            if isinstance(t, list) and t and t[0] in ANIMALS:
                out[t[0]] += 1
    return out


def _shed(priv):
    return (priv or {}).get("shed") or {}


def _prices(mkt):
    return ((mkt or {}).get("prices") or {})


def parse(path):
    data = json.load(open(path, encoding="utf-8"))
    info = data.get("info", {})
    us = _team_index(info)
    them = 1 - us
    steps = data.get("steps") or []
    rows = []
    for t, st in enumerate(steps):
        rec = st[us] if us < len(st) else {}
        opp = st[them] if them < len(st) else {}
        obs = _load(rec.get("observation"))
        oobs = _load(opp.get("observation"))
        act = _load(rec.get("action"))
        if not isinstance(obs, dict) or "farms" not in obs:
            continue
        farms = obs.get("farms") or []
        ofarms = oobs.get("farms") or [] if isinstance(oobs, dict) else []
        my = farms[0] if farms else {}
        op = ofarms[0] if ofarms else {}
        rows.append({
            "t": t,
            "step": int(_f(obs.get("step"), t)),
            "day": int(_f(obs.get("day"), 0)),
            "hour": int(_f(obs.get("hour"), 0)),
            "money": _f((my or {}).get("money")),
            "opp_money": _f((op or {}).get("money")),
            "herd": dict(_herd(my)),
            "opp_herd": dict(_herd(op)),
            "shed": {k: int(_f(v)) for k, v in _shed(obs.get("private")).items()
                     if int(_f(v)) > 0},
            "opp_shed": {k: int(_f(v))
                         for k, v in _shed(oobs.get("private")).items()
                         if int(_f(v)) > 0} if isinstance(oobs, dict) else {},
            "prices": {k: _f(v) for k, v in _prices(obs.get("market")).items()},
            "act": act,
            "reward": _f(rec.get("reward")),
            "opp_reward": _f(opp.get("reward")),
            "shops": (obs.get("town") or {}).get("unlocked_shops") or [],
        })
    return {"path": path, "us": us, "us_name": (info.get("TeamNames") or [])[us:us + 1],
            "opp_name": (info.get("TeamNames") or [])[them:them + 1], "rows": rows,
            "final": rows[-1] if rows else None}


def _requested_sells(act):
    out = defaultdict(int)
    for o in ((act or {}).get("market") or []):
        try:
            if len(o) >= 3 and o[0] == "SELL":
                out[o[1]] += int(o[2])
        except (TypeError, ValueError):
            continue
    return dict(out)


def _requested_buys(act):
    out = defaultdict(int)
    for o in ((act or {}).get("market") or []):
        try:
            if len(o) >= 3 and o[0] in ("BUY_ANIMAL", "BUY_SEED", "BUY_CROP"):
                out[o[0] + ":" + str(o[1])] += int(o[2])
        except (TypeError, ValueError):
            continue
    return dict(out)


def report(g, gap_buckets=True, verbose=False):
    rows = g["rows"]
    if not rows:
        print("no rows")
        return
    fin = rows[-1]
    diff = fin["money"] - fin["opp_money"]
    print("=" * 78)
    print("EP {}  seat{} us={} opp={}".format(
        os.path.basename(g["path"]).replace("episode-", "").replace("-replay.json", ""),
        g["us"], g["us_name"], g["opp_name"]))
    print("final ${:,.0f} vs ${:,.0f}  DIFF ${:+,.0f}  steps={}".format(
        fin["money"], fin["opp_money"], diff, len(rows)))
    print("herd  us={}  opp={}".format(fin["herd"], fin["opp_herd"]))

    # herd trajectory: max total + growth
    def tot(h):
        return sum(h.get(a, 0) for a in ANIMALS)
    best = max(rows, key=lambda r: tot(r["herd"]))
    print("peak herd us={} @day{}  opp peak={} @day{}".format(
        best["herd"], best["day"],
        max(rows, key=lambda r: tot(r["opp_herd"]))["opp_herd"],
        max(rows, key=lambda r: tot(r["opp_herd"]))["day"]))

    if gap_buckets:
        # money-gap by day (first row seen per day = start-of-day snapshot)
        byday = {}
        for r in rows:
            byday.setdefault(r["day"], []).append(r)
        print("\nday  us$      opp$      gap      C/S/G us  C/S/G opp  milk   wool   wheat")
        days = sorted(byday)
        prev = None
        for d in days:
            r = byday[d][0]
            gap = r["money"] - r["opp_money"]
            h, oh = r["herd"], r["opp_herd"]
            px = r["prices"]
            mark = ""
            if prev is not None and prev > 0 and gap < prev < 0:
                mark = "  <-- FLIP" if gap >= 0 else "  <-- gap widens"
            print("{:>3}  {:>8,.0f} {:>8,.0f} {:>+9,.0f}  {}/{}/{}  {}/{}/{}   "
                  "{:>5.0f} {:>5.0f} {:>5.0f}{}".format(
                      d, r["money"], r["opp_money"], gap,
                      h.get("COW", 0), h.get("SHEEP", 0), h.get("GOOSE", 0),
                      oh.get("COW", 0), oh.get("SHEEP", 0), oh.get("GOOSE", 0),
                      px.get("MILK", 0), px.get("WOOL", 0), px.get("WHEAT", 0), mark))
            prev = gap

    # executed sell revenue approximation: sum over steps price*qty(requested)
    # (upper bound; engine partial-fills). Compare us vs opp side unavailable,
    # so report our program + shed trajectory of the big goods.
    rev = defaultdict(float)
    qty = defaultdict(int)
    for r in rows:
        for gname, q in _requested_sells(r["act"]).items():
            qty[gname] += q
            rev[gname] += q * r["prices"].get(gname, 0.0)
    top = sorted(rev.items(), key=lambda kv: -kv[1])[:10]
    print("\nrequested-SELL upper bound (us): " + ", ".join(
        "{} ${:,.0f} ({}u @ px)".format(k, v, qty[k], rows[0]["prices"].get(k, 0))
        for k, v in top))

    buys = defaultdict(int)
    for r in rows:
        for k, q in _requested_buys(r["act"]).items():
            buys[k] += q
    print("requested-BUYS (us): " + (", ".join(
        "{} {}".format(k, v) for k, v in sorted(buys.items())) or "none"))

    if verbose:
        print("\nlast 12 steps:")
        for r in rows[-12:]:
            print("  s{:<4} d{:<3} ${:>8,.0f} vs ${:>8,.0f} shed={} act={}".format(
                r["step"], r["day"], r["money"], r["opp_money"],
                {k: v for k, v in sorted(r["shed"].items()) if v > 0},
                json.dumps(r["act"])[:150]))


def main():
    args = sys.argv[1:]
    verbose = "--verbose" in args or "-v" in args
    args = [a for a in args if not a.startswith("-")]
    paths = []
    for a in args:
        if os.path.isfile(a):
            paths.append(a)
        else:
            base = a if os.path.isabs(a) else os.path.join(ROOT, a)
            paths.extend(sorted(glob.glob(os.path.join(base, "*.json"))))
    if not paths:
        base = os.path.join(ROOT, "rivals", "replays_v86", "*.json")
        paths = sorted(glob.glob(base))
    for p in paths:
        try:
            report(parse(p), verbose=verbose)
        except Exception as exc:  # noqa: BLE001
            print("ERR {}: {}: {}".format(p, type(exc).__name__, exc))


if __name__ == "__main__":
    main()
