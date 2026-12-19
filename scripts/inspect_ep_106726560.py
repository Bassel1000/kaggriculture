import json

path = "rivals/replays/v64/episode-106726560-replay.json"
data = json.load(open(path, encoding='utf-8'))
steps = data.get("steps", [])
print(f"Total steps: {len(steps)}")

# Seat 1 is v64, Seat 0 is Opp
# Let's inspect rewards
print("Final rewards:", steps[-1][0].get("reward"), steps[-1][1].get("reward"))

for s_idx in [0, 24, 48, 72, 96, 120, 144, 168, 192, 216, 240, 288, 336, 384, 432, 480, 528, 576, 624, 672, 696, 712, 715, 719]:
    obs = steps[s_idx][0].get("observation") or {}
    farms = obs.get("farms") or [{}, {}]
    mkt = obs.get("market") or {}
    px = mkt.get("prices") or {}
    
    m0 = farms[0].get("money", 0)
    m1 = farms[1].get("money", 0)
    
    c0 = sum(1 for row in farms[0].get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
    s0 = sum(1 for row in farms[0].get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
    
    c1 = sum(1 for row in farms[1].get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
    s1 = sum(1 for row in farms[1].get("tiles", []) for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
    
    day = s_idx // 24
    print(f"D{day:2d} (s{s_idx:3d}) | Opp: ${m0:7,.0f} ({c0}c,{s0}s) | v64: ${m1:7,.0f} ({c1}c,{s1}s) | Milk Px: ${px.get('MILK',0):3.0f} | Wht Px: ${px.get('WHEAT',0):2.0f} | Wl Px: ${px.get('WOOL',0):3.0f}")
