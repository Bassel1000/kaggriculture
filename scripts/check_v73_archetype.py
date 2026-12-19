"""Two decisive checks on a blowout replay:
A) per-item sell revenue comparison (us vs opp, at emission-step prices)
B) does opp live action stream match one of our 13 plans? first divergence step.
"""
import json
import sys
from collections import defaultdict

OUR = "Bassel Elbahnasy"
PLANS = json.load(open("actions.json"))

path = sys.argv[1]
r = json.load(open(path))
steps = r["steps"]
info = r.get("info", {}) or {}
teams = info.get("TeamNames") or info.get("teamNames") or [None, None]
us = 0 if (teams and teams[0] == OUR) else 1
them = 1 - us


def act(t, pi):
    a = t[pi].get("action", {}) if isinstance(t[pi], dict) else {}
    if isinstance(a, str):
        try:
            a = json.loads(a)
        except Exception:
            a = {}
    return a


def obs(t, pi):
    o = t[pi].get("observation", {}) if isinstance(t[pi], dict) else t[pi].observation
    if isinstance(o, str):
        o = json.loads(o)
    return o


def prices(t):
    o = obs(steps[t], us)
    return ((o.get("market", {}) or {}).get("prices", {}) or {})


# --- A) revenue comparison ---
def revenue(pi):
    tot = defaultdict(lambda: [0, 0.0])
    for t in range(1, len(steps)):
        px = prices(t)
        for o in (act(steps[t], pi).get("market") or []):
            if o and o[0] == "SELL" and len(o) > 2 and int(o[2]) > 0:
                item, qty = o[1], int(o[2])
                p = px.get(item, 0) or 0
                tot[item][0] += qty
                tot[item][1] += qty * p
    return tot


ru, ro = revenue(us), revenue(them)
print("=== A) sell revenue @ emission-step prices ===")
print(f"{'item':12s} {'usQty':>8s} {'usAvgPx':>8s} {'usRev':>10s} | {'oppQty':>8s} {'oppAvgPx':>9s} {'oppRev':>10s}")
items = sorted(set(ru) | set(ro))
tu = to = 0.0
for item in items:
    qu, revu = ru.get(item, [0, 0.0])
    qo, revo = ro.get(item, [0, 0.0])
    tu += revu
    to += revo
    print(f"{item:12s} {qu:8d} {revu/(qu or 1):8.1f} {revu:10,.0f} | {qo:8d} {revo/(qo or 1):9.1f} {revo:10,.0f}")
print(f"{'TOTAL':12s} {'':8s} {'':8s} {tu:10,.0f} | {'':8s} {'':9s} {to:10,.0f}")

# --- B) plan matching (server lag: live action at step t == plan[t-1]) ---
print("\n=== B) opp stream vs plans (lag-corrected) ===")
best = None
for k, tape in enumerate(PLANS):
    div = None
    for i in range(1, min(len(tape), len(steps))):
        live = act(steps[i], them).get("market") or []
        sched = tape[i - 1].get("market") or []
        if live != sched:
            div = i
            break
    if best is None or (div is not None and div > best[1]):
        best = (k, div)
    print(f"plan {k:2d}: first market divergence at step {div}")
print(f"\nbest-matching plan: {best[0]} (diverges at step {best[1]}, day {best[1]//24 if best[1] else '-'})")
