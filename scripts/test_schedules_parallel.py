import json
import copy
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent

def run_single(args):
    r_name, r_path, seed, swap = args
    import sys, pathlib
    ROOT = pathlib.Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(ROOT))
    import kaggle_environments
    import build.main_v63 as v63

    sched = json.load(open(r_path))
    def r_agent(obs, config=None):
        day = int(obs.get("day", 0) or 0)
        hour = int(obs.get("hour", 0) or 0)
        raw = obs.get("step", None)
        step = int(raw) if raw is not None else (day * 24 + hour)
        idx = min(step, len(sched) - 1)
        base = copy.deepcopy(sched[idx] or {})
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        farm = (obs.get("farms", []) or [{}])[seat]
        n = len(farm.get("hands", []) or [])
        hands = list(base.get("hands") or [])
        if len(hands) < n: hands += [["PASS"]] * (n - len(hands))
        base["hands"] = hands[:n]
        return {
            "farmer": list(base.get("farmer") or ["PASS"]),
            "hands": [list(h or ["PASS"]) for h in (base.get("hands") or [])],
            "market": [list(o) for o in (base.get("market") or [])][:10]
        }

    p0, p1 = (r_agent, v63.agent) if swap else (v63.agent, r_agent)
    env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
    env.run([p0, p1])
    r_v63 = env.steps[-1][1 if swap else 0].reward or 0
    r_opp = env.steps[-1][0 if swap else 1].reward or 0
    return r_name, seed, swap, r_v63, r_opp

if __name__ == "__main__":
    rivals = {
        "omni_sheep": str(ROOT / "rivals" / "schedules" / "omni_sheep.json"),
        "elo1528_hero": str(ROOT / "rivals" / "schedules" / "elo1528_hero.json"),
        "crop_dusta_154k": str(ROOT / "rivals" / "schedules" / "crop_dusta_s0_154k.json"),
        "doubao_sheep": str(ROOT / "rivals" / "schedules" / "doubao_sheep.json"),
    }

    tasks = []
    for r_name, r_path in rivals.items():
        for s in range(4):
            for swap in (False, True):
                tasks.append((r_name, r_path, s, swap))

    print(f"Running {len(tasks)} parallel games on 8 workers...", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_single, tasks))

    by_rival = {}
    for r_name, seed, swap, r_v63, r_opp in results:
        by_rival.setdefault(r_name, []).append((seed, swap, r_v63, r_opp))

    print("\n=== v63 Head-to-Head Tournament Results ===", flush=True)
    for r_name, games in by_rival.items():
        wins = sum(1 for _, _, ra, rb in games if ra > rb)
        ties = sum(1 for _, _, ra, rb in games if abs(ra - rb) < 1e-3)
        losses = sum(1 for _, _, ra, rb in games if ra < rb and abs(ra - rb) >= 1e-3)
        avg_v = sum(ra for _, _, ra, _ in games) / len(games)
        avg_o = sum(rb for _, _, _, rb in games) / len(games)
        print(f"v63 vs {r_name:16s}: {wins}W - {ties}T - {losses}L | Avg: ${avg_v:,.0f} vs ${avg_o:,.0f} (Margin: {avg_v - avg_o:+,.0f})", flush=True)
        for s, swap, ra, rb in sorted(games):
            d = ra - rb
            tag = "WIN" if d > 1e-3 else ("TIE" if abs(d) < 1e-3 else "LOSS")
            print(f"   Seed {s} Seat {1 if swap else 0}: v63=${ra:,.0f} vs Opp=${rb:,.0f} ({d:+,.0f}) -> {tag}", flush=True)
