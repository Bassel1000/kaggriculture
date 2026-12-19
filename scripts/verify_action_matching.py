import json
import importlib.util

spec = importlib.util.spec_from_file_location("built_v55", "build/main_v55.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# Test an episode where v55 was Seat 0
ep_s0 = 104888564
rep0 = json.load(open(f"rivals/replays/v55/episode-{ep_s0}-replay.json"))

print("=== SEAT 0 (Episode 104888564) ===")
for t in range(5):
    obs = rep0["steps"][t][0]["observation"]
    out = mod.agent(obs)
    exec_act = rep0["steps"][t+1][0]["action"]
    m_match = (out.get("market") == exec_act.get("market"))
    f_match = (out.get("farmer") == exec_act.get("farmer"))
    print(f"t={t}: out_farmer={out.get('farmer')}, exec_next_farmer={exec_act.get('farmer')} | match f:{f_match} m:{m_match}")

# Test an episode where v55 was Seat 1
ep_s1 = 104901541
rep1 = json.load(open(f"rivals/replays/v55/episode-{ep_s1}-replay.json"))

print("\n=== SEAT 1 (Episode 104901541) ===")
for t in range(5):
    obs = rep1["steps"][t][1]["observation"]
    out = mod.agent(obs)
    exec_act = rep1["steps"][t+1][1]["action"]
    m_match = (out.get("market") == exec_act.get("market"))
    f_match = (out.get("farmer") == exec_act.get("farmer"))
    print(f"t={t}: out_farmer={out.get('farmer')}, exec_next_farmer={exec_act.get('farmer')} | match f:{f_match} m:{m_match}")
