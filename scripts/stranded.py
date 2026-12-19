"""Quantify STRANDED sellable inventory: shed goods we hold but never order sold.

The t626 forensics (EP 114830027) showed 19 STRAWBERRY (~$110 ea) sitting in
the shed while our own order list asked for SELL STRAWBERRY 2 and the
opponent dumped all 21 -- a $3.3k single-step swing. This measures the
phenomenon across every replay so the fix is sized, not anecdotal.

For each step: value of shed goods that are (a) in PRODUCTS (sellable per
kaggriculture.py line 596), (b) priced above a floor, and (c) NOT covered by
any SELL order we issued that step. Reports the worst windows.

Usage:
  python scripts/stranded.py --dir rivals/replays_v86
  python scripts/stranded.py --dir rivals/replays_v86_win --floor 5
"""
import glob
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forensic_losses import _load, _f, _us_index, ROOT  # noqa: E402

# SELL only quotes for item in PRODUCTS (kaggriculture.py:596). Animals are NOT
# sellable -- they are dead money if stranded.
PRODUCTS = ("WHEAT", "CARROT", "TOMATO", "STRAWBERRY", "MELON", "EGG",
            "MILK", "WOOL", "FERTILIZER")
ANIMALS = ("COW", "SHEEP", "GOOSE")
ANIMAL_COST = {"COW": 400, "SHEEP": 500, "GOOSE": 300}


def analyze(path, floor=5.0):
    data = json.load(open(path, encoding="utf-8"))
    info = data["info"]
    us = _us_index(info)
    steps = data["steps"]
    eid = os.path.basename(path).replace("episode-", "").replace("-replay.json", "")

    stranded_val = []       # per-step $ left unsold
    stranded_qty = defaultdict(int)
    worst = []
    animal_strand = []      # per-step animal count stuck in shed
    lost_money = 0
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
        selling = defaultdict(int)
        for order in (act.get("market") or []):
            try:
                if len(order) >= 3 and order[0] == "SELL":
                    selling[order[1]] += int(order[2])
            except (TypeError, ValueError, IndexError):
                continue

        val = 0.0
        for g in PRODUCTS:
            have = shed.get(g, 0)
            if have <= 0:
                continue
            p = px.get(g, 0.0)
            if p <= floor:
                continue
            unsold = have - selling.get(g, 0)
            if unsold > 0:
                val += unsold * p
                stranded_qty[g] += unsold
        stranded_val.append((t, int(_f(o.get("step"), t)), int(_f(o.get("day"))), val, dict(shed)))

        n_animals = sum(shed.get(a, 0) for a in ANIMALS)
        if n_animals:
            lost = sum(shed.get(a, 0) * ANIMAL_COST[a] for a in ANIMALS)
            animal_strand.append((t, int(_f(o.get("day"))), n_animals, lost))

    worst = sorted(stranded_val, key=lambda x: -x[3])[:12]
    total_steps = len(stranded_val)
    at_risk = sum(1 for _, _, _, v, _ in stranded_val if v > 0)
    peak = max(stranded_val, key=lambda x: x[3]) if stranded_val else None
    return {
        "eid": eid, "us": us, "opp": info["TeamNames"][1 - us],
        "steps": total_steps, "at_risk_steps": at_risk,
        "peak_usd": peak[3] if peak else 0.0,
        "peak_step": peak[1] if peak else 0, "peak_day": peak[2] if peak else 0,
        "worst": worst, "qty": dict(stranded_qty),
        "animals": animal_strand,
        "animal_final": animal_strand[-1] if animal_strand else None,
        "animal_lost": animal_strand[-1][3] if animal_strand else 0,
    }


def main():
    args = sys.argv[1:]
    floor = 5.0
    if "--floor" in args:
        i = args.index("--floor")
        floor = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    paths = []
    for a in [x for x in args if not x.startswith("-")]:
        base = a if os.path.isabs(a) else os.path.join(ROOT, a)
        if os.path.isdir(base):
            paths.extend(sorted(glob.glob(os.path.join(base, "*.json"))))
        else:
            paths.append(base)
    if not paths:
        paths = sorted(glob.glob(os.path.join(ROOT, "rivals", "replays_v86", "*.json")))

    res = [analyze(p, floor) for p in paths]
    print("FLOOR = ${:.0f}/unit (below this we do NOT want to sell)\n".format(floor))
    print("{:<12} {:<22} {:>6} {:>8} {:>9} {:>10} {:>9}".format(
        "EP", "opp", "steps", "at_risk", "peak$", "peak_step", "anim_lost"))
    for r in res:
        print("{:<12} {:<22} {:>6} {:>8} {:>9,.0f} {:>10} {:>9,.0f}".format(
            r["eid"], str(r["opp"])[:22], r["steps"], r["at_risk_steps"],
            r["peak_usd"], r["peak_step"], r["animal_lost"]))
    for r in res:
        print("\n=== EP {} vs {} ===".format(r["eid"], r["opp"]))
        print("  stranded by good: " + (", ".join(
            "{}={}".format(k, v) for k, v in sorted(r["qty"].items(), key=lambda kv: -kv[1])) or "none"))
        print("  worst stranded windows (step, day, $unsold, shed):")
        for t, s, d, v, shed in r["worst"][:6]:
            if v <= 0:
                break
            print("    t{:<4} s{:<4} d{:<3} ${:>8,.0f}  {}".format(
                t, s, d, v, {k: vv for k, vv in sorted(shed.items())}))
        if r["animals"]:
            print("  animals stuck in shed: {} steps, final n={} (${:,.0f} dead)".format(
                len(r["animals"]), r["animal_final"][2], r["animal_lost"]))


if __name__ == "__main__":
    main()
