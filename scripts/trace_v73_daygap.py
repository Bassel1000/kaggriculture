"""Per-day money delta + channel breakdown for a v73 blowout replay."""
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


# money by day
print("day |   our$   |   opp$   |  delta")
for day in range(0, 30):
    t = min(day * 24, len(steps) - 1)
    m_us = (obs(steps[t], us).get("farms", []) or [])[us].get("money", 0)
    m_th = (obs(steps[t], them).get("farms", []) or [])[them].get("money", 0)
    flag = " <<<" if (m_th - m_us) > 3000 and day > 0 else ""
    print(f"{day:3d} | {m_us:8.0f} | {m_th:8.0f} | {m_th - m_us:+8.0f}{flag}")

# daily market ops for first 10 days
d0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
d1_ = int(sys.argv[3]) if len(sys.argv) > 3 else 10
print(f"\n--- daily market ops (days {d0}-{d1_ - 1}) ---")
for day in range(d0, d1_):
    for t in range(day * 24, min((day + 1) * 24, len(steps))):
        a_us = act(steps[t], us).get("market") or []
        a_th = act(steps[t], them).get("market") or []
        if a_us or a_th:
            pass
    # condensed: per day totals of each op type
    from collections import Counter
    cu, co = Counter(), Counter()
    for t in range(day * 24, min((day + 1) * 24, len(steps))):
        for o in (act(steps[t], us).get("market") or []):
            if o:
                cu[(o[0], o[1] if len(o) > 1 else None)] += int(o[2]) if len(o) > 2 else 1
        for o in (act(steps[t], them).get("market") or []):
            if o:
                co[(o[0], o[1] if len(o) > 1 else None)] += int(o[2]) if len(o) > 2 else 1
    keys = sorted(set(cu) | set(co))
    line = []
    for k in keys:
        if cu[k] or co[k]:
            line.append(f"{k[0]}{'/' + str(k[1]) if k[1] else ''}: us={cu[k]} opp={co[k]}")
    if line:
        print(f"d{day}: " + " | ".join(line))
