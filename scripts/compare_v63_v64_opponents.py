import json

sub_63 = json.load(open("rivals/episodes/v63/sub_56057136.json", encoding="utf-8"))
sub_64 = json.load(open("rivals/episodes/v64/sub_56083003.json", encoding="utf-8"))

def parse_sub(eps, target_sub):
    parsed = []
    for e in eps:
        ep_obj = e.get("episode") or e
        eid = ep_obj.get("id")
        agents = ep_obj.get("agents") or []
        v_idx = None
        opp_idx = None
        for i, a in enumerate(agents):
            if a.get("submissionId") == target_sub:
                v_idx = i
            else:
                opp_idx = i
        if v_idx is not None:
            v_a = agents[v_idx]
            o_a = agents[opp_idx] if opp_idx is not None else {}
            parsed.append({
                "eid": eid,
                "v_idx": v_idx,
                "v_rew": v_a.get("reward"),
                "o_rew": o_a.get("reward"),
                "opp_sub": o_a.get("submissionId"),
                "v_before": v_a.get("initialScore"),
                "v_after": v_a.get("updatedScore"),
                "o_before": o_a.get("initialScore"),
                "o_after": o_a.get("updatedScore"),
            })
    parsed.reverse() # chronological
    return [p for p in parsed if p["v_rew"] is not None and p["o_rew"] is not None]

p63 = parse_sub(sub_63, 56057136)
p64 = parse_sub(sub_64, 56083003)

print(f"v63 total matches: {len(p63)} | v64 total matches: {len(p64)}")
print(f"\n--- v63 at match 55 vs v64 at match 55 ---")
p63_55 = p63[:55]
p64_55 = p64[:55]

w63 = sum(1 for p in p63_55 if p["v_rew"] > p["o_rew"])
l63 = sum(1 for p in p63_55 if p["v_rew"] < p["o_rew"])
t63 = len(p63_55) - w63 - l63

w64 = sum(1 for p in p64_55 if p["v_rew"] > p["o_rew"])
l64 = sum(1 for p in p64_55 if p["v_rew"] < p["o_rew"])
t64 = len(p64_55) - w64 - l64

print(f"v63 (first 55): {w63}W - {t63}T - {l63}L ({w63/55*100:.1f}%) | Elo at m55: {p63_55[-1]['v_after']:.1f}")
print(f"v64 (first 55): {w64}W - {t64}T - {l64}L ({w64/55*100:.1f}%) | Elo at m55: {p64_55[-1]['v_after']:.1f}")

print("\n--- Match 1 to 55 Elo progression ---")
print(f"{'Match':<6} | {'v63 Elo':<10} | {'v63 Opp Elo':<12} | {'v63 Res':<8} | {'v64 Elo':<10} | {'v64 Opp Elo':<12} | {'v64 Res':<8}")
print("-" * 75)
for i in range(55):
    p_3 = p63_55[i]
    p_4 = p64_55[i]
    r3 = "WIN" if p_3["v_rew"] > p_3["o_rew"] else ("LOSS" if p_3["v_rew"] < p_3["o_rew"] else "TIE")
    r4 = "WIN" if p_4["v_rew"] > p_4["o_rew"] else ("LOSS" if p_4["v_rew"] < p_4["o_rew"] else "TIE")
    e3 = f"{p_3['v_after']:.1f}" if p_3['v_after'] else "N/A"
    oe3 = f"{p_3['o_before']:.1f}" if p_3['o_before'] else "N/A"
    e4 = f"{p_4['v_after']:.1f}" if p_4['v_after'] else "N/A"
    oe4 = f"{p_4['o_before']:.1f}" if p_4['o_before'] else "N/A"
    print(f"{i+1:<6} | {e3:<10} | {oe3:<12} | {r3:<8} | {e4:<10} | {oe4:<12} | {r4:<8}")
