"""Dissect fresh ladder replays: teams, scores, opp program digest."""
import json
import sys
from collections import Counter

OUR = "Bassel Elbahnasy"

for path in sys.argv[1:]:
    print("=" * 78)
    print(path)
    r = json.load(open(path))
    steps = r["steps"]
    info = r.get("info", {}) or {}
    teams = info.get("TeamNames") or info.get("teamNames") or [None, None]
    safe = [str(t).encode("ascii", "replace").decode() if t else None for t in teams]
    print("teams:", safe)
    us = 0 if (teams and teams[0] == OUR) else 1
    them = 1 - us
    # final money
    last = steps[-1]
    def money(pi, t):
        o = t[pi].get("observation", {}) if isinstance(t[pi], dict) else t[pi].observation
        if isinstance(o, str):
            o = json.loads(o)
        return (o.get("farms", []) or [])[pi].get("money", 0)
    print(f"final: us(p{us})=${money(us, last):,.0f} them(p{them})=${money(them, last):,.0f}")
    # opp program digest from actions
    mk = Counter(); hires = 0; lands = 0
    buys = Counter(); sells = Counter()
    herd_peak = (0, 0, 0); hires_by_day = Counter()
    for t in steps[1:]:
        a = t[them].get("action", {}) if isinstance(t[them], dict) else {}
        if isinstance(a, str):
            try: a = json.loads(a)
            except Exception: a = {}
        for o in (a.get("market") or []):
            if not o: continue
            mk[o[0]] += 1
            if o[0] == "HIRE": hires += 1
            if o[0] == "BUY_LAND": lands += 1
            if o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_PRODUCT"):
                buys[(o[0], o[1])] += int(o[2])
            if o[0] == "SELL": sells[o[1]] += int(o[2])
    # peak herd from final farm + shed? use obs at d20
    t = min(20 * 24, len(steps) - 1)
    o = steps[t][them].get("observation", {}) if isinstance(steps[t][them], dict) else steps[t][them].observation
    if isinstance(o, str): o = json.loads(o)
    f = (o.get("farms", []) or [])[them]
    cw = sh = go = 0
    crops = Counter()
    for row in f["tiles"]:
        for c in row:
            if isinstance(c, dict) and "animal" in c:
                if c.get("animal") == "COW": cw += 1
                elif c.get("animal") == "SHEEP": sh += 1
                elif c.get("animal") == "GOOSE": go += 1
            elif isinstance(c, dict) and c.get("kind") == "PLANT":
                crops[c.get("crop")] += 1
    print(f"d20 herd: {cw}C/{sh}S/{go}G crops: {dict(crops)}")
    print(f"hires: {hires} lands: {lands}")
    print("buys:", dict(buys))
    print("sells:", dict(sells))
