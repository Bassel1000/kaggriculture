import json
import copy
import kaggle_environments
import build.main_v63 as v63

def make_schedule_agent(sched_path):
    sched = json.load(open(sched_path))
    def ag(obs, config=None):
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
    return ag

rivals = {
    "omni_sheep": "rivals/schedules/omni_sheep.json",
    "elo1528_hero": "rivals/schedules/elo1528_hero.json",
    "crop_dusta_154k": "rivals/schedules/crop_dusta_s0_154k.json",
    "doubao_sheep": "rivals/schedules/doubao_sheep.json",
}

print("=== Benchmarking v63 against Rivals across Seeds 0-3 (8 games each) ===")
for r_name, r_path in rivals.items():
    r_agent = make_schedule_agent(r_path)
    wins = 0
    losses = 0
    ties = 0
    v63_scores = []
    opp_scores = []
    
    for s in range(4):
        for swap in (False, True):
            p0, p1 = (r_agent, v63.agent) if swap else (v63.agent, r_agent)
            env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": s, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=False)
            env.run([p0, p1])
            r_v63 = env.steps[-1][1 if swap else 0].reward or 0
            r_opp = env.steps[-1][0 if swap else 1].reward or 0
            v63_scores.append(r_v63)
            opp_scores.append(r_opp)
            diff = r_v63 - r_opp
            if diff > 0: wins += 1
            elif diff < 0: losses += 1
            else: ties += 1
            
    avg_v = sum(v63_scores) / len(v63_scores)
    avg_o = sum(opp_scores) / len(opp_scores)
    print(f"v63 vs {r_name:16s}: {wins}W - {ties}T - {losses}L | Avg: ${avg_v:,.0f} vs ${avg_o:,.0f} (Margin: {avg_v - avg_o:+,.0f})")
