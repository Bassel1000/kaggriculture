import kaggle_environments
import importlib.util
from collections import defaultdict

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "agent"]:
        if hasattr(mod, attr): return getattr(mod, attr)
    raise ValueError("no agent")

ag_56 = load("build/main_v56.py", "v56")
ag_boatlee = load("rivals/boatlee/boatlee_v21_decoded.py", "boatlee")

# Run Seed 0: Seat 0 = v56, Seat 1 = Boatlee
env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4})
steps = env.run([ag_56, ag_boatlee])

r56 = steps[-1][0].reward
r_boat = steps[-1][1].reward
print(f"=== MATCH RESULT (Seed 0, Seat 0 = v56, Seat 1 = Boatlee) ===")
print(f"v56 Reward:     ${r56:,.0f}")
print(f"Boatlee Reward: ${r_boat:,.0f}")
print(f"Difference:     ${r56 - r_boat:+,.0f}")

# Check town shops unlocked
town = steps[-1][0]["observation"].get("town", {})
print("Unlocked shops in this game:", town.get("unlocked_shops"))

# Compare sales, purchases, animals, crops
sales = [defaultdict(int), defaultdict(int)]
buys = [defaultdict(float), defaultdict(float)]
for st in range(len(steps)):
    for p in (0, 1):
        act = steps[st][p].get("action", {}) or {}
        mkt = act.get("market", [])
        for o in mkt:
            if o[0] == "SELL":
                sales[p][o[1]] += o[2]
            elif o[0] in ("BUY_PRODUCT", "BUY_SEED", "BUY_ANIMAL", "BUY_LAND"):
                item = o[1] if len(o) > 1 else "LAND"
                qty = o[2] if len(o) > 2 else 1
                buys[p][item] += qty
            elif o[0] == "HIRE":
                buys[p]["HIRE"] += 1

print("\n--- Sales Comparison ---")
print(f"{'Item':12s} | {'v56 Sold':10s} | {'Boatlee Sold':12s} | {'Diff':8s}")
print("-" * 50)
for it in sorted(set(list(sales[0].keys()) + list(sales[1].keys()))):
    print(f"{it:12s} | {sales[0][it]:10d} | {sales[1][it]:12d} | {sales[0][it] - sales[1][it]:+8d}")

print("\n--- Buys Comparison ---")
print(f"{'Item':12s} | {'v56 Buys':10s} | {'Boatlee Buys':12s} | {'Diff':8s}")
print("-" * 50)
for it in sorted(set(list(buys[0].keys()) + list(buys[1].keys()))):
    print(f"{it:12s} | {buys[0][it]:10.0f} | {buys[1][it]:12.0f} | {buys[0][it] - buys[1][it]:+8.0f}")

# Check money progression by day
print("\n--- Money Progression ---")
for d in range(0, 30, 3):
    st = d * 24
    m0 = steps[st][0]["observation"]["farms"][0]["money"]
    m1 = steps[st][0]["observation"]["farms"][1]["money"]
    print(f"Day {d:2d}: v56 = ${m0:7,.0f} | Boatlee = ${m1:7,.0f} | Diff = ${m0 - m1:+7,.0f}")
print(f"Final : v56 = ${r56:7,.0f} | Boatlee = ${r_boat:7,.0f} | Diff = ${r56 - r_boat:+7,.0f}")

