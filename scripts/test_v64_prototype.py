import copy
import json
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent

def run_test(args):
    import sys, pathlib
    ROOT = pathlib.Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(ROOT))
    import kaggle_environments
    import build.main_v63 as v63

    seed, swap, mode = args
    
    # Enhanced v64 candidate wrapper around v63
    def v64_agent(obs, config=None):
        fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
        step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
        obs["step"] = step

        # Get raw stanislav base action
        act = v63._stan_agent(obs)
        if step == 0:
            return act

        mkt = obs.get("market") or {}
        px = mkt.get("prices") or {}
        priv = obs.get("private") or {}
        shed = priv.get("shed") or {}

        try:
            milk_px = float(px.get("MILK", 160) or 160)
        except (ValueError, TypeError):
            milk_px = 160.0
        try:
            wheat_px = float(px.get("WHEAT", 25) or 25)
        except (ValueError, TypeError):
            wheat_px = 25.0
        try:
            wool_px = float(px.get("WOOL", 200) or 200)
        except (ValueError, TypeError):
            wool_px = 200.0

        # 1. Enhanced Anti-Glut Gate: trigger if milk <= 25 and wheat >= 28 (negative EV feed)
        suppress_wheat_feed = (milk_px <= 25.0 and wheat_px >= 28.0) or (milk_px <= 15.0 and wheat_px >= 25.0)

        raw_mkt = act.get("market") or []
        cleaned_mkt = []
        sell_items = set()

        for o in raw_mkt:
            if not (isinstance(o, (list, tuple)) and o):
                continue
            cmd = o[0]
            # Anti-glut wheat buy suppression
            if cmd == "BUY_PRODUCT" and len(o) >= 2 and o[1] == "WHEAT" and suppress_wheat_feed:
                continue
            # Filter phantom sells and cap quantities to actual shed count
            if cmd == "SELL" and len(o) >= 2 and step < 712:
                it = o[1]
                have = max(0, int(shed.get(it, 0) or 0))
                if have <= 0:
                    continue
                qty = o[2] if len(o) >= 3 else 1
                capped_qty = min(qty, have)
                cleaned_mkt.append(["SELL", it, capped_qty])
                sell_items.add(it)
                continue
            cleaned_mkt.append(o)

        # 2. Mid-Game Wool Monetization: sell surplus wool when price is prime (>= 180)
        wool_have = max(0, int(shed.get("WOOL", 0) or 0))
        if wool_have >= 2 and wool_px >= 180.0 and "WOOL" not in sell_items and len(cleaned_mkt) < 10 and step < 712:
            cleaned_mkt.append(["SELL", "WOOL", wool_have])

        act["market"] = cleaned_mkt[:10]
        return v63._apply_terminal_liquidation(v63._suppress_low_ev_fertilizer(act, obs), obs, step)

    p0, p1 = (v63.agent, v64_agent) if swap else (v64_agent, v63.agent)
    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    env.run([p0, p1])
    r_v64 = env.steps[-1][1 if swap else 0].reward or 0
    r_v63 = env.steps[-1][0 if swap else 1].reward or 0
    return seed, swap, r_v64, r_v63

if __name__ == "__main__":
    tasks = [(s, swap, "h2h") for s in range(8) for swap in (False, True)]
    print(f"Running {len(tasks)} head-to-head games of v64 candidate vs v63...", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(run_test, tasks))

    w = sum(1 for _, _, ra, rb in res if ra > rb)
    t = sum(1 for _, _, ra, rb in res if abs(ra - rb) < 1e-3)
    l = sum(1 for _, _, ra, rb in res if ra < rb and abs(ra - rb) >= 1e-3)
    avg_64 = sum(ra for _, _, ra, _ in res) / len(res)
    avg_63 = sum(rb for _, _, _, rb in res) / len(res)

    print("\n=== Head-to-Head Results: v64 Candidate vs v63 ===", flush=True)
    print(f"Record: {w}W - {t}T - {l}L | Avg: ${avg_64:,.0f} vs ${avg_63:,.0f} (Margin: {avg_64 - avg_63:+,.0f})", flush=True)
    for s, swap, ra, rb in sorted(res):
        d = ra - rb
        tag = "WIN" if d > 1e-3 else ("TIE" if abs(d) < 1e-3 else "LOSS")
        print(f"  Seed {s} Seat {1 if swap else 0}: v64=${ra:,.0f} vs v63=${rb:,.0f} ({d:+,.0f}) -> {tag}", flush=True)
