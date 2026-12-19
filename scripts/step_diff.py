"""Step-level divergence finder: find the FIRST step where our action differs
from the opponent's, and the steps that move the money gap most.

On near-clone boards the whole game is decided by a handful of steps; this
localizes them exactly instead of eyeballing day buckets.

Usage:
  python scripts/step_diff.py rivals/replays_v86/episode-114830027-replay.json
  python scripts/step_diff.py --top 20 <path>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forensic_losses import _load, _f, _us_index  # noqa: E402


def _fingerprint(act):
    """Order-insensitive-ish canonical form of an action for equality tests."""
    if not isinstance(act, dict):
        return json.dumps(act, sort_keys=True)
    out = {}
    for k in ("farmer",):
        out[k] = act.get(k)
    out["hands"] = [list(h) if isinstance(h, list) else h for h in (act.get("hands") or [])]
    mkt = []
    for o in (act.get("market") or []):
        if isinstance(o, list):
            mkt.append(tuple(o))
    out["market"] = sorted(mkt, key=lambda t: tuple(str(x) for x in t))
    return json.dumps(out, sort_keys=True)


def main():
    args = sys.argv[1:]
    top = 15
    if "--top" in args:
        i = args.index("--top")
        top = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    path = args[0]
    data = json.load(open(path, encoding="utf-8"))
    info = data["info"]
    us = _us_index(info)
    them = 1 - us
    steps = data["steps"]

    rows = []
    for t, st in enumerate(steps):
        o = _load(st[us].get("observation"))
        oo = _load(st[them].get("observation"))
        if not isinstance(o, dict) or "farms" not in o:
            continue
        f = o["farms"]
        my, op = f[us], f[them]
        rows.append({
            "t": t, "step": int(_f(o.get("step"), t)), "day": int(_f(o.get("day"))),
            "hour": int(_f(o.get("hour"))),
            "my": _f(my.get("money")), "opp": _f(op.get("money")),
            "gap": _f(my.get("money")) - _f(op.get("money")),
            "a_us": _load(st[us].get("action")), "a_op": _load(st[them].get("action")),
            "shed_us": {k: int(_f(v)) for k, v in
                        ((o.get("private") or {}).get("shed") or {}).items() if _f(v) > 0},
            "shed_op": {k: int(_f(v)) for k, v in
                        ((oo.get("private") or {}).get("shed") or {}).items() if _f(v) > 0},
            "px": {k: _f(v) for k, v in
                   ((o.get("market") or {}).get("prices") or {}).items()},
        })

    eid = os.path.basename(path).replace("episode-", "").replace("-replay.json", "")
    print("EP {} us_seat={} opp={} final ${:,.0f} vs ${:,.0f} ({:+,.0f})".format(
        eid, us, info["TeamNames"][them], rows[-1]["my"], rows[-1]["opp"], rows[-1]["gap"]))

    diffs = [r for r in rows if _fingerprint(r["a_us"]) != _fingerprint(r["a_op"])]
    print("action-differing steps: {}/{}".format(len(diffs), len(rows)))
    if diffs:
        print("first divergence: t{} step{} d{} h{}".format(
            diffs[0]["t"], diffs[0]["step"], diffs[0]["day"], diffs[0]["hour"]))

    # biggest gap moves
    moves = []
    for i in range(1, len(rows)):
        moves.append((rows[i]["gap"] - rows[i - 1]["gap"], rows[i]))
    moves.sort(key=lambda x: abs(x[0]), reverse=True)
    print("\nTOP {} gap-moving steps:" .format(top))
    print("   Δgap      t  step  day hr |    us$      opp$ | shed us / opp")
    for d, r in moves[:top]:
        print("{:>+9,.0f} {:>4} {:>5} {:>3} {:>2} | {:>8,.0f} {:>9,.0f} | {} / {}".format(
            d, r["t"], r["step"], r["day"], r["hour"], r["my"], r["opp"],
            r["shed_us"], r["shed_op"]))
        print("      US: " + json.dumps(r["a_us"])[:190])
        print("      OP: " + json.dumps(r["a_op"])[:190])

    if diffs:
        print("\nFIRST 8 DIVERGENCES:")
        for r in diffs[:8]:
            print("t{} step{} d{} h{} gap {:+,.0f}".format(
                r["t"], r["step"], r["day"], r["hour"], r["gap"]))
            print("   US: " + json.dumps(r["a_us"])[:230])
            print("   OP: " + json.dumps(r["a_op"])[:230])


if __name__ == "__main__":
    main()
