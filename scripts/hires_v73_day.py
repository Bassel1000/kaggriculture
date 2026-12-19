"""Count hires per day per seat for a replay."""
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


print("day | hires_us | hires_opp | hands_us | hands_opp")
for day in range(0, 29):
    t0, t1 = day * 24, min((day + 1) * 24, len(steps))
    hu = sum(1 for t in range(t0, t1) for o in (act(steps[t], us).get("market") or []) if o and o[0] == "HIRE")
    ho = sum(1 for t in range(t0, t1) for o in (act(steps[t], them).get("market") or []) if o and o[0] == "HIRE")
    tu = min(t1, len(steps) - 1)
    fu = (obs(steps[tu], us).get("farms", []) or [])[us]
    fo = (obs(steps[tu], them).get("farms", []) or [])[them]
    nu = len(fu.get("hands") or [])
    no = len(fo.get("hands") or [])
    tot_hu = sum(1 for t in range(0, t1) for o in (act(steps[t], us).get("market") or []) if o and o[0] == "HIRE")
    tot_ho = sum(1 for t in range(0, t1) for o in (act(steps[t], them).get("market") or []) if o and o[0] == "HIRE")
    print(f"{day:3d} | {hu:8d} | {ho:9d} | {nu:8d} | {no:9d} | cum us={tot_hu} opp={tot_ho}")
