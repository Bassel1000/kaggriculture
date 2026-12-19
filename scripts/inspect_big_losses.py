import json

with open("rivals/episodes/v55/loss_details.json", "r", encoding="utf-8") as f:
    losses = json.load(f)

# Sort by diff ascending (biggest loss first)
losses.sort(key=lambda x: x["diff"])

print(f"=== TOP 10 BIGGEST LOSSES ===")
for l in losses[:10]:
    print(f"\n=======================================================")
    print(f"Ep {l['eid']} | Seat {l['seat']} | Diff: {l['diff']:+,.0f} | Opp {l['opp_sub']} (Score: {l['osb']})")
    print(f"v55 Reward: ${l['v55_r']:,.0f} vs Opp Reward: ${l['opp_r']:,.0f}")
    print(f"v55 Buys:  {l['spent_v55']}")
    print(f"Opp Buys:  {l['spent_opp']}")
    print(f"v55 Sells: {l['rev_v55']}")
    print(f"Opp Sells: {l['rev_opp']}")
    print(f"v55 End Inv: {l['inv_v55']}")
    print(f"Opp End Inv: {l['inv_opp']}")
