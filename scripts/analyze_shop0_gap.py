"""Where does shop0 open the gap vs v69live? money curves + herd + prices."""
import json
from collections import defaultdict

r = json.load(open("bench_shop0_panel.json"))
games = [g for g in r if g["b"] == "v68b"]
print(f"shop0 vs v69live: {len(games)} games")
for g in games:
    ma, mb = g["money_a"], g["money_b"]
    idx = list(range(0, len(ma), 6))
    gaps = [int(ma[i] - mb[i]) for i in idx]
    ha = [tuple(x) for x in g["herd_a"][::6]]
    hb = [tuple(x) for x in g["herd_b"][::6]]
    late = g["prices"][-5:]
    milk = [p.get("MILK") for p in late]
    wool = [p.get("WOOL") for p in late]
    print(f"seed {g['seed']} {'S1' if g['swap'] else 'S0'} final {g['margin']:+.0f} "
          f"board {g['board']} div_d{g['div_day']}")
    print(f"  gap/5d: {gaps}")
    print(f"  herdA: {ha} herdB: {hb}")
    print(f"  late milk/wool: {list(zip(milk, wool))}")
