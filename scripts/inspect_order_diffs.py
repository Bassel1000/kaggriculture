import json, glob, os, sys

# Let's inspect step 713 to 719 on every downloaded replay
# Compare the market orders v64 made vs what v63 would have made
# And calculate the execution of those market orders!

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build.main_v63 as v63
import build.main_v64 as v64

all_eps = json.load(open("rivals/episodes/v64/sub_56083003.json", encoding="utf-8"))
ep_seats = {}
for e in all_eps:
    ep_obj = e.get("episode") or e
    eid = str(ep_obj.get("id"))
    for i, a in enumerate(ep_obj.get("agents") or []):
        if a.get("submissionId") == 56083003:
            ep_seats[eid] = i

for p in sorted(glob.glob("rivals/replays/v64/episode-*-replay.json")):
    eid = os.path.basename(p).split("-")[1]
    v_seat = ep_seats.get(eid)
    if v_seat is None:
        continue
    d = json.load(open(p, encoding='utf-8'))
    steps = d.get("steps", [])
    
    print(f"\n--- Episode {eid} (Seat {v_seat}) ---")
    for s in [673, 697, 713, 714, 715]:
        if s >= len(steps):
            continue
        obs = steps[s][v_seat].get("observation")
        if not obs:
            continue
        a63 = v63.agent(obs)
        a64 = v64.agent(obs)
        m63 = a63.get("market") or []
        m64 = a64.get("market") or []
        if m63 != m64:
            px = (obs.get("market") or {}).get("prices") or {}
            print(f"Step {s}:")
            print(f"   Prices: MILK={px.get('MILK')}, WHEAT={px.get('WHEAT')}, WOOL={px.get('WOOL')}, STRAW={px.get('STRAWBERRY')}, CARROT={px.get('CARROT')}, FERT={px.get('FERTILIZER')}")
            print(f"   v63 orders: {m63}")
            print(f"   v64 orders: {m64}")
