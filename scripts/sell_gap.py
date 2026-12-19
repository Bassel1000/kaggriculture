"""Measure SELL under-ordering: we hold stock above a price floor but request
less than we hold, letting a rival flood the market first.

Engine truth (kaggriculture.py):
- SELL only quotes for item in PRODUCTS (line 596) -- ANIMALS are unsellable.
- The market loop is per-unit lockstep; both players quote at the SAME
  pre-commit inventory (line 591-624), so the first mover's extra units push
  the shared price down for everyone. Front-running a rival's dump is worth
  real money (EP 114830027 t626: they dumped 21 STRAWBERRY, we sold 2, -$3.3k).

For each step: shed stock of a good priced above `floor` minus what we asked
to sell. We call the shortfall "uncovered". Sorts the worst per game.

Usage:
  python scripts/sell_gap.py --dir rivals/replays_v86
  python scripts/sell_gap.py --dir rivals/replays_v86 --floor 20 --top 8
"""
import glob
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forensic_losses import _load, _f, _us_index, ROOT  # noqa: E402

PRODUCTS = ("WHEAT", "CARROT", "TOMATO", "STRAWBERRY", "MELON", "EGG",
            "MILK", "WOOL", "FERTILIZER")
ANIMALS = ("COW", "SHEEP", "GOOSE")
ANIMAL_COST = {"COW": 400, "SHEEP": 500, "GOOSE": 300}


def _selling(act):
    out = defaultdict(int)
    for o in ((act or {}).get("market") or []):
        try:
            if len(o) >= 3 and o[0] == "SELL":
                out[o[1]] += int(o[2])
        except (TypeError, ValueError, IndexError):
            continue
    return out


def analyze(path, floor=5.0):
    data = json.load(open(path, encoding="utf-8"))
    info = data["info"]
    us = _us_index(info)
    steps = data["steps"]
    eid = os.path.basename(path).replace("episode-", "").replace("-replay.json", "")

    events = []          # (usd, step, day, good, have, asked, px, slots_used, hires)
    free_slot_steps = 0  # steps where we had <10 orders AND uncovered stock
    best_free = []       # the actionable subset: a free order slot existed
    for t, st in enumerate(steps):
        if us >= len(st):
            continue
        o = _load(st[us].get("observation"))
        if not isinstance(o, dict) or "farms" not in o:
            continue
        shed = {k: int(_f(v)) for k, v in
                ((o.get("private") or {}).get("shed") or {}).items() if _f(v) > 0}
        px = {k: _f(v) for k, v in
              ((o.get("market") or {}).get("prices") or {}).items()}
        act = _load(st[us].get("action")) or {}
        mkt = act.get("market") or []
        asking = _selling(act)
        hires = sum(1 for x in mkt if isinstance(x, list) and x and x[0] == "HIRE")
        step = int(_f(o.get("step"), t))
        day = int(_f(o.get("day")))
        step_usd = 0.0
        for g in PRODUCTS:
            have = shed.get(g, 0)
            p = px.get(g, 0.0)
            if have <= 0 or p <= floor:
                continue
            short = have - asking.get(g, 0)
            if short <= 0:
                continue
            usd = short * p
            step_usd += usd
            events.append((usd, step, day, g, have, asking.get(g, 0), p, len(mkt), hires))
        if step_usd > 0:
            if len(mkt) < 10:
                free_slot_steps += 1
                best_free.append((step_usd, step, day, len(mkt), hires,
                                  {g: (shed.get(g, 0), asking.get(g, 0), px.get(g, 0))
                                   for g in PRODUCTS
                                   if shed.get(g, 0) > 0 and px.get(g, 0) > floor}))
    events.sort(reverse=True)
    best_free.sort(reverse=True)
    return {"eid": eid, "opp": info["TeamNames"][1 - us], "events": events,
            "free": best_free, "free_steps": free_slot_steps}


def main():
    args = sys.argv[1:]
    floor, top = 5.0, 6
    for flag, cast in (("--floor", float), ("--top", int)):
        if flag in args:
            i = args.index(flag)
            floor = cast(args[i + 1]) if flag == "--floor" else floor
            top = cast(args[i + 1]) if flag == "--top" else top
            args = args[:i] + args[i + 2:]
    paths = []
    for a in args:
        base = a if os.path.isabs(a) else os.path.join(ROOT, a)
        if os.path.isdir(base):
            paths.extend(sorted(glob.glob(os.path.join(base, "*.json"))))
        elif os.path.isfile(base):
            paths.append(base)
    if not paths:
        paths = sorted(glob.glob(os.path.join(ROOT, "rivals", "replays_v86", "*.json")))

    res = [analyze(p, floor) for p in paths]
    print("FLOOR ${:.0f}/unit\n".format(floor))
    print("{:<12} {:<20} {:>7} {:>10} {:>10}".format(
        "EP", "opp", "events", "worst$", "free-slot$"))
    for r in res:
        worst = r["events"][0][0] if r["events"] else 0
        free = sum(e[0] for e in r["free"])
        print("{:<12} {:<20} {:>7} {:>10,.0f} {:>10,.0f}".format(
            r["eid"], str(r["opp"])[:20], len(r["events"]), worst, free))
    for r in res:
        print("\n=== EP {} vs {} ===".format(r["eid"], r["opp"]))
        print("  worst uncovered steps (a free order slot existed -> actionable):")
        for usd, step, day, nslots, hires, detail in r["free"][:top]:
            print("   s{:<4} d{:<3} ${:>7,.0f}  orders={} hires={}".format(
                step, day, usd, nslots, hires))
            for g, (have, ask, p) in sorted(detail.items()):
                short = have - ask
                if short > 0:
                    print("        {:<11} have={:<3} ask={:<3} px=${:<5.0f} short={:<3} "
                          "= ${:,.0f}".format(g, have, ask, p, short, short * p))


if __name__ == "__main__":
    main()
