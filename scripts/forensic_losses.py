"""Forensics for Kaggriculture live replays: money-gap localization + mechanism.

Replay structure (verified on v86 episodes, 2026-09-28):
- `steps[t][p]` is the record for SEAT p. Its `observation` (dict, sometimes a
  JSON string) contains BOTH farms: `farms[0]`/`farms[1]`. So read OUR farm as
  `obs["farms"][us]` and the opponent's as `obs["farms"][them]` from EITHER
  seat's observation -- they agree.
- `private` is per-seat: read the opponent's shed from `steps[t][them]`.
- Animals live in `tiles` as PASTURE dicts with an `animal` key, NOT as
  `["COW", ...]` tile lists. `PLANT` dicts carry `crop`.
- `market.prices` is shared (one market).

Usage:
  python scripts/forensic_losses.py --dir rivals/replays_v86
  python scripts/forensic_losses.py --dir rivals/replays_v86 -v
  python scripts/forensic_losses.py path/to/episode-114825517-replay.json
"""
import glob
import json
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ANIMALS = ("COW", "SHEEP", "GOOSE")
OUR_NAMES = ("bassel", "elbahnasy")


def _load(v):
    return json.loads(v) if isinstance(v, str) else v


def _f(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def _us_index(info):
    names = [str(n).lower() for n in (info.get("TeamNames") or [])]
    for i, n in enumerate(names):
        if any(k in n for k in OUR_NAMES):
            return i
    return 0


def _herd(tiles):
    out = defaultdict(int)
    for row in tiles or []:
        for t in row or []:
            if isinstance(t, dict) and t.get("kind") == "PASTURE":
                a = t.get("animal")
                if a in ANIMALS:
                    out[a] += 1
    return dict(out)


def _crops(tiles):
    out = defaultdict(int)
    for row in tiles or []:
        for t in row or []:
            if isinstance(t, dict) and t.get("kind") == "PLANT":
                out[t.get("crop")] += 1
    return dict(out)


def _nz(d):
    return {k: int(_f(v)) for k, v in (d or {}).items() if int(_f(v)) > 0}


def parse(path):
    data = json.load(open(path, encoding="utf-8"))
    info = data.get("info", {})
    names = info.get("TeamNames") or []
    us = _us_index(info)
    them = 1 - us
    steps = data.get("steps") or []
    rows = []
    for t, st in enumerate(steps):
        if us >= len(st) or them >= len(st):
            continue
        obs = _load(st[us].get("observation"))
        oobs = _load(st[them].get("observation"))
        if not isinstance(obs, dict) or "farms" not in obs:
            continue
        of = obs.get("farms") or []
        oo = oobs.get("farms") or [] if isinstance(oobs, dict) else []
        my, op = (of[us] if us < len(of) else {}), (oo[them] if them < len(oo) else {})
        rows.append({
            "t": t,
            "step": int(_f(obs.get("step"), t)),
            "day": int(_f(obs.get("day"))),
            "hour": int(_f(obs.get("hour"))),
            "money": _f(my.get("money")),
            "opp_money": _f(op.get("money")),
            "herd": _herd(my.get("tiles")),
            "opp_herd": _herd(op.get("tiles")),
            "crops": _crops(my.get("tiles")),
            "opp_crops": _crops(op.get("tiles")),
            "shed": _nz((obs.get("private") or {}).get("shed")),
            "opp_shed": _nz((oobs.get("private") or {}).get("shed"))
            if isinstance(oobs, dict) else {},
            "hands": len(my.get("hands") or []),
            "opp_hands": len(op.get("hands") or []),
            "quads": len(my.get("unlocked_quadrants") or []),
            "prices": {k: _f(v) for k, v in
                       ((obs.get("market") or {}).get("prices") or {}).items()},
            "act": _load(st[us].get("action")),
            "shops": (obs.get("town") or {}).get("unlocked_shops") or [],
        })
    return {"path": path, "us": us, "us_name": names[us:us + 1],
            "opp_name": names[them:them + 1], "rows": rows,
            "rewards": data.get("rewards")}


def _orders(act, kind):
    out = defaultdict(int)
    for o in ((act or {}).get("market") or []):
        try:
            if len(o) >= 3 and o[0] == kind:
                out[o[1]] += int(o[2])
        except (TypeError, ValueError, IndexError):
            continue
    return dict(out)


def _hand_ops(act):
    c = defaultdict(int)
    for h in ((act or {}).get("hands") or []):
        try:
            c[h[0]] += 1
        except (TypeError, IndexError):
            continue
    return dict(c)


def report(g, verbose=False):
    rows = g["rows"]
    if not rows:
        print("no rows")
        return {}
    fin = rows[-1]
    diff = fin["money"] - fin["opp_money"]
    eid = os.path.basename(g["path"]).replace("episode-", "").replace("-replay.json", "")
    print("=" * 90)
    print("EP {}  seat{} us={} opp={}  steps={}".format(
        eid, g["us"], g["us_name"], g["opp_name"], len(rows)))
    print("final ${:,.0f} vs ${:,.0f}   DIFF ${:+,.0f}".format(
        fin["money"], fin["opp_money"], diff))
    print("final herd us={} opp={} | crops us={} opp={}".format(
        fin["herd"], fin["opp_herd"], fin["crops"], fin["opp_crops"]))

    def tot(h):
        return sum(h.get(a, 0) for a in ANIMALS)

    pk = max(rows, key=lambda r: tot(r["herd"]))
    po = max(rows, key=lambda r: tot(r["opp_herd"]))
    print("peak herd us={}@d{} ({})   opp={}@d{} ({})".format(
        pk["herd"], pk["day"], sum(tot(pk["herd"]) and
                                   [pk["herd"].get(a, 0) for a in ANIMALS] or []),
        po["opp_herd"], po["day"], po["opp_herd"]))

    byday = defaultdict(list)
    for r in rows:
        byday[r["day"]].append(r)
    print("\nday |    us$      opp$       gap | us C/S/G  opp C/S/G | hands | "
          "milk  wool  wheat  straw  fert")
    prev = None
    for d in sorted(byday):
        r = byday[d][0]
        gap = r["money"] - r["opp_money"]
        h, oh, px = r["herd"], r["opp_herd"], r["prices"]
        mark = ""
        if prev is not None:
            if prev > 0 >= gap:
                mark = "  <== FLIP"
            elif prev <= 0 > gap:
                mark = "  <== recovered"
            elif abs(gap - prev) > 4000:
                mark = "  <== gap {:+,.0f}".format(gap - prev)
        print("{:>3} | {:>8,.0f} {:>9,.0f} {:>+9,.0f} |  {}/{}/{}    {}/{}/{}   | "
              "{:>2}/{:<2} | {:>4.0f} {:>4.0f} {:>5.0f} {:>5.0f} {:>4.0f}{}".format(
                  d, r["money"], r["opp_money"], gap,
                  h.get("COW", 0), h.get("SHEEP", 0), h.get("GOOSE", 0),
                  oh.get("COW", 0), oh.get("SHEEP", 0), oh.get("GOOSE", 0),
                  r["hands"], r["opp_hands"],
                  px.get("MILK", 0), px.get("WOOL", 0), px.get("WHEAT", 0),
                  px.get("STRAWBERRY", 0), px.get("FERTILIZER", 0), mark))
        prev = gap

    sells, buyq, rev = defaultdict(int), defaultdict(int), defaultdict(float)
    handc = defaultdict(int)
    for r in rows:
        for k, q in _orders(r["act"], "SELL").items():
            sells[k] += q
            rev[k] += q * r["prices"].get(k, 0.0)
        for k, q in _orders(r["act"], "BUY_ANIMAL").items():
            buyq[k] += q
        for k, q in _orders(r["act"], "BUY_SEED").items():
            buyq["SEED:" + str(k)] += q
        for k, q in _hand_ops(r["act"]).items():
            handc[k] += q
    print("\nSELL requested (upper bound) + hand ops (us):")
    for k, v in sorted(rev.items(), key=lambda kv: -kv[1])[:10]:
        print("   SELL {:<12} {:>5}u  ~${:>9,.0f}".format(k, sells[k], v))
    print("   BUYS: " + (", ".join("{}={}".format(k, v) for k, v in sorted(buyq.items())) or "none"))
    print("   HAND OPS: " + (", ".join("{}={}".format(k, v) for k, v in sorted(handc.items())) or "none"))

    # terminal-window detail: last 72 steps (d27-29) sells by good
    term = defaultdict(int)
    for r in rows[-96:]:
        for k, q in _orders(r["act"], "SELL").items():
            term[k] += q
    print("   TERMINAL SELL requests (last 96 steps): " + (", ".join(
        "{}={}".format(k, v) for k, v in sorted(term.items(), key=lambda kv: -kv[1])) or "none"))
    print("   final shed us={}  opp={}".format(fin["shed"], fin["opp_shed"]))

    if verbose:
        print("\nlast 15 steps:")
        for r in rows[-15:]:
            print("  s{:<4} d{:<3} ${:>8,.0f} vs ${:>8,.0f} shed={} mkt={}".format(
                r["step"], r["day"], r["money"], r["opp_money"], r["shed"],
                json.dumps(r["act"])[:170]))
    return {"eid": eid, "diff": diff, "gap": diff, "rows": rows, "g": g}


def main():
    args = sys.argv[1:]
    verbose = any(a in ("-v", "--verbose") for a in args)
    args = [a for a in args if not a.startswith("-")]
    paths = []
    for a in args:
        if os.path.isfile(a):
            paths.append(a)
        else:
            base = a if os.path.isabs(a) else os.path.join(ROOT, a)
            paths.extend(sorted(glob.glob(os.path.join(base, "*.json"))))
    if not paths:
        paths = sorted(glob.glob(os.path.join(ROOT, "rivals", "replays_v86", "*.json")))
    out = []
    for p in paths:
        try:
            out.append(report(parse(p), verbose=verbose))
        except Exception as exc:  # noqa: BLE001
            print("ERR {}: {}: {}".format(p, type(exc).__name__, exc))
    if out:
        print("\n" + "=" * 90)
        print("SUMMARY (sorted by diff):")
        for r in sorted(out, key=lambda r: r["diff"]):
            print("  EP {} {:>+9,.0f}".format(r["eid"], r["diff"]))


if __name__ == "__main__":
    main()
