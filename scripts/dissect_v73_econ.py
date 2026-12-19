"""Compare our vs opponent economy in v73 blowout replays: herd, sells, hires, money curve."""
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
    us = 0 if (teams and teams[0] == OUR) else 1
    them = 1 - us

    def obs(t, pi):
        o = t[pi].get("observation", {}) if isinstance(t[pi], dict) else t[pi].observation
        if isinstance(o, str):
            o = json.loads(o)
        return o

    last = steps[-1]
    def money(pi):
        return (obs(last, pi).get("farms", []) or [])[pi].get("money", 0)
    print(f"final: us(p{us})=${money(us):,.0f} them(p{them})=${money(them):,.0f}")

    for pi, tag in ((us, "US"), (them, "OPP")):
        mk = Counter(); hires = 0; lands = 0
        buys = Counter(); sells = Counter()
        for t in steps[1:]:
            a = t[pi].get("action", {}) if isinstance(t[pi], dict) else (t[pi].action if hasattr(t[pi], "action") else {})
            if isinstance(a, str):
                try:
                    a = json.loads(a)
                except Exception:
                    a = {}
            for o in (a.get("market") or []):
                if not o:
                    continue
                mk[o[0]] += 1
                if o[0] == "HIRE":
                    hires += 1
                elif o[0] == "BUY_LAND":
                    lands += 1
                elif o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_PRODUCT"):
                    buys[(o[0], o[1])] += int(o[2])
                elif o[0] == "SELL":
                    sells[o[1]] += int(o[2])
        print(f"[{tag}] hires: {hires} lands: {lands}")
        print(f"[{tag}] buys: {dict(buys)}")
        print(f"[{tag}] sells: {dict(sells)}")

    # money curve every 72 steps (3 days)
    mc_us, mc_them = [], []
    for t in range(0, len(steps), 72):
        o_us, o_th = obs(steps[t], us), obs(steps[t], them)
        mc_us.append((obs(last, us).get("farms", []) or [])[us].get("money", 0))
        mc_them.append((obs(last, them).get("farms", []) or [])[them].get("money", 0))
    curve_us = []
    curve_them = []
    for t in range(0, len(steps), 72):
        o_us = obs(steps[t], us).get("farms", [])[us]
        o_th = obs(steps[t], them).get("farms", [])[them]
        curve_us.append(int(o_us.get("money", 0)))
        curve_them.append(int(o_th.get("money", 0)))
    print("US  money curve:", curve_us)
    print("OPP money curve:", curve_them)
