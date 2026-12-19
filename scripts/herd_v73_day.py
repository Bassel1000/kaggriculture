"""Herd + tile census at a given day for both seats in a replay."""
import json
import sys
from collections import Counter

OUR = "Bassel Elbahnasy"

path = sys.argv[1]
day = int(sys.argv[2]) if len(sys.argv) > 2 else 14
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


t = min(day * 24, len(steps) - 1)
for pi, tag in ((us, "US"), (them, "OPP")):
    f = (obs(steps[t], pi).get("farms", []) or [])[pi]
    herd = Counter()
    crops = Counter()
    crops_ready = Counter()
    for row in f["tiles"]:
        for c in row:
            if isinstance(c, dict) and "animal" in c:
                herd[c.get("animal")] += 1
            elif isinstance(c, dict) and c.get("kind") == "PLANT":
                crops[c.get("crop")] += 1
                if c.get("ready", c.get("mature", 0)):
                    crops_ready[c.get("crop")] += 1
    print(f"[{tag}] money={f.get('money'):,.0f} hands={len(f.get('hands') or [])} "
          f"herd={dict(herd)} crops={dict(crops)} ready={dict(crops_ready)}")
    print(f"[{tag}] shed={f.get('shed')} inv={(f.get('inventories') or [{}])[0] if f.get('inventories') else {}}")
