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

    seed, swap = args
    
    # Enhanced v64 candidate
    def v64_agent(obs, config=None):
        fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
        step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
        obs["step"] = step

        act = v63._stan_agent(obs)
        if step == 0:
            return act

        # 1. Anti-glut feed gate: ONLY active from Day 16+ (step >= 384) to protect early growth!
        if step >= 384:
            px = (obs.get("market") or {}).get("prices") or {}
            try:
                milk_px = float(px.get("MILK", 160) or 160)
            except (ValueError, TypeError):
                milk_px = 160.0
            try:
                wheat_px = float(px.get("WHEAT", 25) or 25)
            except (ValueError, TypeError):
                wheat_px = 25.0

            # Suppress wheat feed purchases if milk is crashed and wheat is expensive
            # Also unconditionally on Days 28-29 (step >= 672) when feed has 0 time to generate revenue
            if step >= 672 or (milk_px <= 20.0 and wheat_px >= 28.0) or (milk_px <= 15.0 and wheat_px >= 25.0):
                act["market"] = [
                    o for o in (act.get("market") or [])
                    if not (isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == "BUY_PRODUCT" and o[1] == "WHEAT")
                ]

        # 2. Enhanced Terminal Liquidation Stack:
        # Front-run fragile at 713, 714, 715; backfill slots with high-impact goods at 715
        if step < 712:
            return v63._suppress_low_ev_fertilizer(act, obs)

        result = copy.deepcopy(act or {})
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        farms = list(obs.get("farms", []) or [])
        farm = farms[seat] if seat < len(farms) else {}
        private = obs.get("private") or {}
        shed = private.get("shed") or {}
        prices = (obs.get("market") or {}).get("prices") or {}
        inventories = private.get("inventories") or []
        tiles = list(farm.get("tiles", []) or [])
        f_pos_raw = farm.get("farmer") or [4, 4]
        farmer_pos = (int(f_pos_raw[0]), int(f_pos_raw[1]))
        farmer_inv = inventories[0] if len(inventories) > 0 else {}
        hands_pos = farm.get("hands") or []

        fx, fy = farmer_pos
        f_tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
        result["farmer"] = v63._worker_terminal_action(farmer_pos, farmer_inv, f_tile, step, list(result.get("farmer") or ["PASS"]))

        hands_act = list(result.get("hands") or [])
        while len(hands_act) < len(hands_pos):
            hands_act.append(["PASS"])
        for h_idx, h_pos_raw in enumerate(hands_pos):
            h_pos = (int(h_pos_raw[0]), int(h_pos_raw[1]))
            h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
            hx, hy = h_pos
            h_tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
            orig_act = list(hands_act[h_idx] or ["PASS"])
            hands_act[h_idx] = v63._worker_terminal_action(h_pos, h_inv, h_tile, step, orig_act)
        result["hands"] = hands_act

        dropped = {}
        if result.get("farmer") == ["DROP"]:
            for it, count in farmer_inv.items():
                if it in v63._SELLABLE:
                    dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))
        for h_idx, h_pos_raw in enumerate(hands_pos):
            if h_idx < len(hands_act) and hands_act[h_idx] == ["DROP"]:
                h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
                for it, count in h_inv.items():
                    if it in v63._SELLABLE:
                        dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))

        # At steps 713, 714, 715: front-run fragile goods
        if step in (713, 714, 715):
            cands = []
            for item in v63._FRAGILE_ITEMS:
                qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                if qty > 0:
                    try:
                        p = float(prices.get(item, 1) or 1)
                    except (ValueError, TypeError):
                        p = 1.0
                    cands.append((v63._dollar_impact(item, qty, p), qty * p, item, qty))
            cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            fragile_sells = [["SELL", item, qty] for _, _, item, qty in cands]

            # At step 715: backfill remaining slots with highest-impact non-fragile goods!
            if step == 715 and len(fragile_sells) < 10:
                fragile_items_sold = set(item for _, _, item, _ in cands)
                other_cands = []
                for item in v63._SELLABLE:
                    if item not in fragile_items_sold:
                        qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                        if qty > 0:
                            try:
                                p = float(prices.get(item, 1) or 1)
                            except (ValueError, TypeError):
                                p = 1.0
                            other_cands.append((v63._dollar_impact(item, qty, p), qty * p, item, qty))
                other_cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
                backfill_sells = [["SELL", item, qty] for _, _, item, qty in other_cands]
                combined_sells = (fragile_sells + backfill_sells)[:10]
                result["market"] = combined_sells
            else:
                existing = [
                    o for o in (act.get("market") or [])
                    if not (isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == "SELL" and o[1] in v63._FRAGILE_ITEMS)
                ]
                result["market"] = (fragile_sells + existing)[:10]

        elif step >= 716:
            cands = []
            for item in v63._SELLABLE:
                qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                if qty > 0:
                    try:
                        p = float(prices.get(item, 1) or 1)
                    except (ValueError, TypeError):
                        p = 1.0
                    cands.append((v63._dollar_impact(item, qty, p), qty * p, item, qty))
            if cands:
                cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
                result["market"] = [["SELL", item, qty] for _, _, item, qty in cands[:10]]
            else:
                result["market"] = list(act.get("market") or [])

        return v63._suppress_low_ev_fertilizer(result, obs)

    p0, p1 = (v63.agent, v64_agent) if swap else (v64_agent, v63.agent)
    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    env.run([p0, p1])
    r_v64 = env.steps[-1][1 if swap else 0].reward or 0
    r_v63 = env.steps[-1][0 if swap else 1].reward or 0
    return seed, swap, r_v64, r_v63

if __name__ == "__main__":
    tasks = [(s, swap) for s in range(4) for swap in (False, True)]
    print(f"Running {len(tasks)} games of Candidate vs v63 across seeds 0-3...", flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(run_test, tasks))

    w = sum(1 for _, _, ra, rb in res if ra > rb)
    t = sum(1 for _, _, ra, rb in res if abs(ra - rb) < 1e-3)
    l = sum(1 for _, _, ra, rb in res if ra < rb and abs(ra - rb) >= 1e-3)
    avg_64 = sum(ra for _, _, ra, _ in res) / len(res)
    avg_63 = sum(rb for _, _, _, rb in res) / len(res)

    print("\n=== Results: Safe Enhanced Candidate vs v63 Baseline ===", flush=True)
    print(f"Score: {w}W - {t}T - {l}L | Avg: ${avg_64:,.0f} vs ${avg_63:,.0f} (Margin: {avg_64 - avg_63:+,.0f})", flush=True)
    for s, swap, ra, rb in sorted(res):
        d = ra - rb
        tag = "WIN" if d > 1e-3 else ("TIE" if abs(d) < 1e-3 else "LOSS")
        print(f"  Seed {s} Seat {1 if swap else 0}: v64=${ra:,.0f} vs v63=${rb:,.0f} ({d:+,.0f}) -> {tag}", flush=True)
