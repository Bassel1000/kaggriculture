import json, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build.main_v63 as v63
import build.main_v64 as v64

sub_id = 56083003
with open("rivals/episodes/v64/sub_56083003.json", "r", encoding="utf-8") as f:
    all_eps = json.load(f)

ep_seats = {}
for e in all_eps:
    ep_obj = e.get("episode") or e
    eid = str(ep_obj.get("id"))
    for i, a in enumerate(ep_obj.get("agents") or []):
        if a.get("submissionId") == sub_id:
            ep_seats[eid] = i

for p in sorted(glob.glob("rivals/replays/v64/episode-*-replay.json")):
    d = json.load(open(p, encoding='utf-8'))
    steps = d.get("steps", [])
    eid = os.path.basename(p).split("-")[1]
    v_seat = ep_seats.get(eid)
    if v_seat is None:
        print(f"Skipping {eid}: v_seat not found")
        continue

    diff_steps = []
    feed_gate_v64 = []
    feed_gate_v63 = []
    terminal_diffs = []

    for s_idx in range(len(steps) - 1):
        obs = steps[s_idx][v_seat].get("observation")
        if not obs:
            continue
        # evaluate v63 and v64
        a63 = v63.agent(obs)
        a64 = v64.agent(obs)

        if a63 != a64:
            diff_steps.append(s_idx)
            m63 = a63.get("market") or []
            m64 = a64.get("market") or []
            if m63 != m64:
                if s_idx < 712:
                    diff_type = f"Midgame market (s{s_idx}): v63={m63} vs v64={m64}"
                else:
                    diff_type = f"Terminal market (s{s_idx}): v63={m63} vs v64={m64}"
                terminal_diffs.append((s_idx, diff_type))
            else:
                terminal_diffs.append((s_idx, f"Worker action diff: a63={a63} vs a64={a64}"))

    print(f"\nEp {eid} (v_seat={v_seat}): {len(diff_steps)} diff steps: {diff_steps[:15]}")
    for s_idx, desc in terminal_diffs[:8]:
        print(f"   {desc}")
