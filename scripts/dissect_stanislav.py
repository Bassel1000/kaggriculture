import json, sys, collections

path = r"D:\Kaggle\Kaggriculture\rivals\schedules\stanislav_cow.json"
sched = json.load(open(path))

print(f"Schedule length: {len(sched)}")

hires_per_day = collections.defaultdict(int)
market_by_type = collections.Counter()
animals_bought = collections.Counter()
land_buys = []

for step, act in enumerate(sched):
    day = step // 24
    hour = step % 24
    mkt = act.get("market") or []
    for op in mkt:
        if not op: continue
        cmd = op[0]
        market_by_type[cmd] += 1
        if cmd == "HIRE":
            hires_per_day[day] += 1
        elif cmd == "BUY_ANIMAL":
            animals_bought[(day, op[1])] += (int(op[2]) if len(op) > 2 else 1)
        elif cmd == "BUY_LAND":
            land_buys.append((step, day, hour, op))

print("\n--- ANIMALS BOUGHT ---")
for (d, a), q in sorted(animals_bought.items()):
    print(f"Day {d:2d}: BUY_ANIMAL {a} x{q}")

print("\n--- LAND BUYS ---")
for l in land_buys:
    print(l)

print("\n--- HIRES PER DAY ---")
tot_hires = 0
for d in range(30):
    h = hires_per_day[d]
    tot_hires += h
    print(f"Day {d:2d}: {h:2d} hires")
print(f"Total hires: {tot_hires}")

print("\n--- MARKET OPS COUNT ---")
for k, v in market_by_type.most_common():
    print(f"{k}: {v}")

print("\n--- SELLS PER PRODUCT ---")
sells = collections.Counter()
for step, act in enumerate(sched):
    for op in (act.get("market") or []):
        if op and op[0] == "SELL":
            sells[op[1]] += (int(op[2]) if len(op) > 2 else 1)
for k, v in sells.most_common():
    print(f"{k:12s}: {v:5d} units sold")
