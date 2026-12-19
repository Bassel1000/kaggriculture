"""Step-level money/ops trace for days [d0,d1) of a replay, both seats."""
import json
import sys

OUR = "Bassel Elbahnasy"

path = sys.argv[1]
d0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
d1 = int(sys.argv[3]) if len(sys.argv) > 3 else 10

r = json.load(open(path))
steps = r["steps"]
info = r.get("info", {}) or {}
teams = info.get("TeamNames") or info.get("teamNames") or [None, None]
us = 0 if (teams and teams[0] == OUR) else 1
them = 1 - us


def obs(t, pi):
    o = t[pi].get("observation", {}) if isinstance(t[pi], dict) else t[pi].observation
    if isinstance(o, str):
        o = json.loads(o)
    return o


def act(t, pi):
    a = t[pi].get("action", {}) if isinstance(t[pi], dict) else {}
    if isinstance(a, str):
        try:
            a = json.loads(a)
        except Exception:
            a = {}
    return a


prev = {us: None, them: None}
for t in range(d0 * 24, min(d1 * 24, len(steps))):
    o_us = obs(steps[t], us).get("farms", [])[us]
    o_th = obs(steps[t], them).get("farms", [])[them]
    m_us, m_th = o_us.get("money", 0), o_th.get("money", 0)
    a_us = act(steps[t], us).get("market") or []
    a_th = act(steps[t], them).get("market") or []
    if a_us or a_th or prev[us] != m_us or prev[them] != m_th:
        prices = (obs(steps[t], us).get("market", {}) or {}).get("prices", {})
        line = f"s{t}: us={m_us:.0f} ({a_us}) opp={m_th:.0f} ({a_th})"
        if prices:
            line += f" px={prices}"
        print(line)
    prev[us], prev[them] = m_us, m_th
