"""Replay-driven SELL price check: what avg prices did each side get in the blowout?"""
import json
import sys

OUR = "Bassel Elbahnasy"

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


# For every emission with SELL ops, record item, qty, and price at that step.
from collections import defaultdict
tot = defaultdict(lambda: [0, 0.0])  # item -> [qty, revenue]
for t in range(1, len(steps)):
    px = ((obs(steps[t], us).get("market", {}) or {}).get("prices", {}) or {})
    for o in (act(steps[t], us).get("market") or []):
        if o and o[0] == "SELL":
            item, qty = o[1], int(o[2])
            p = px.get(item, 0) or 0
            tot[item][0] += qty
            tot[item][1] += qty * p
print("US sells: item, qty, avg px")
for item, (q, rev) in sorted(tot.items()):
    print(f"  {item}: {q} @ {rev / (q or 1):.1f}")

tot2 = defaultdict(lambda: [0, 0.0])
for t in range(1, len(steps)):
    px = ((obs(steps[t], them).get("market", {}) or {}).get("prices", {}) or {})
    for o in (act(steps[t], them).get("market") or []):
        if o and o[0] == "SELL":
            item, qty = o[1], int(o[2])
            p = px.get(item, 0) or 0
            tot[item][0] += qty
            tot[item][1] += qty * p
print("OPP sells: item, qty, avg px")
for item, (q, rev) in sorted(tot2.items()) if False else sorted(tot.items()):
    pass
