"""New-architecture benchmark harness (v70+).

Why this exists: v63-v69 benches report only final $ and W/T/L on seeds 0-7
vs a thin panel. The 1300-Elo wall is structural (sheep-heavy beaters on
crash boards, gap opens d15-20), so the harness must measure WHERE money
diverges, on WHAT boards, and with WHAT seat asymmetry -- not just who won.

Features vs bench_v68b.py:
- Telemetry per game: per-day money curves, herd snapshots, price snapshots.
- Board classification per game: NORMAL / MILK_CRASH / TRIPLE_CRASH.
- Seat-debiased reporting: per-seed pair net (S0+S1)/2 + asymmetry flag.
- Crash-split margins: avg margin on crash boards vs normal boards.
- Divergence day: first day the money gap exceeds $5k and never closes.
- JSON dump for post-hoc analysis (--out).
- Generic agents: any file path with an `agent` attr; --panel presets.

Boards (from STATE.md forensics):
- MILK_CRASH: milk $1 by ~d20 + wool pinned $190-250 + strawberry $1.
- TRIPLE_CRASH: milk/wool/strawberry ALL ~$1 (e.g. ep 107509814).

Usage:
  .venv\\Scripts\\python.exe scripts/bench_newarch.py --help
  .venv\\Scripts\\python.exe scripts/bench_newarch.py --quick        # 2 seeds, fast smoke
  .venv\\Scripts\\python.exe scripts/bench_newarch.py --full         # 8 seeds x panel
  .venv\\Scripts\\python.exe scripts/bench_newarch.py --a build/main_v68b.py --b rivals/sheep_spar.py --seeds 0,1,5 --out out.json
"""
import argparse
import importlib.util
import json
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_CC, DEFAULT_CS = 24, 4  # engine defaults (kaggriculture.py:733-734)

PANEL = {
    "v68b": ROOT / "build" / "main_v68b.py",
    "v68a": ROOT / "build" / "main_v68.py",
    "spar": ROOT / "rivals" / "sheep_spar.py",
    "c95": ROOT / "rivals" / "kernels" / "c95_main.py",
    "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
}


def _obs_get(step_data):
    """Return observation dict from a live env StepData (dict or object)."""
    if isinstance(step_data, dict):
        return step_data.get("observation", {}) or {}
    return getattr(step_data, "observation", {}) or {}


def _reward_get(step_data):
    if isinstance(step_data, dict):
        return float(step_data.get("reward") or 0)
    return float(getattr(step_data, "reward", 0) or 0)


def _count_herd(tiles):
    cow = sheep = 0
    try:
        for row in (tiles or []):
            for c in (row or []):
                if isinstance(c, dict):
                    a = c.get("animal")
                    if a == "COW":
                        cow += 1
                    elif a == "SHEEP":
                        sheep += 1
    except Exception:
        pass
    return cow, sheep


def classify_board(price_curve):
    """price_curve: list of {MILK, WOOL, STRAWBERRY} dicts sampled over season.

    Returns (board_type, detail). Uses late-game (last third) medians.
    """
    if not price_curve:
        return "UNKNOWN", {}
    late = price_curve[len(price_curve) * 2 // 3:]
    def med(key):
        vals = sorted(p.get(key, 0) for p in late)
        return vals[len(vals) // 2] if vals else 0
    milk, wool, straw = med("MILK"), med("WOOL"), med("STRAWBERRY")
    detail = {"milk": milk, "wool": wool, "straw": straw}
    if milk <= 2 and wool <= 5 and straw <= 2:
        return "TRIPLE_CRASH", detail
    if milk <= 5 and 140 <= wool <= 280:
        return "MILK_CRASH", detail
    if milk <= 10:
        return "SOFT_CRASH", detail
    return "NORMAL", detail


def divergence_day(money_a, money_b, thresh=5000.0):
    """First day index where |gap| >= thresh and keeps sign to the end."""
    if not money_a or not money_b or len(money_a) != len(money_b):
        return -1
    final_gap = money_a[-1] - money_b[-1]
    if abs(final_gap) < thresh:
        return -1
    sign = 1 if final_gap > 0 else -1
    for d in range(len(money_a)):
        g = money_a[d] - money_b[d]
        if sign * g >= thresh:
            # verify it never flips sign afterwards
            rest = [money_a[k] - money_b[k] for k in range(d, len(money_a))]
            if all(sign * x > 0 for x in rest):
                return d
    return -1


def run_single_game(args):
    path_a, name_a, path_b, name_b, seed, swap = args
    sys.path.insert(0, str(ROOT))
    import kaggle_environments

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["agent", "kaggle_submission_agent", "_kaggle_submission_entrypoint"]:
            if hasattr(mod, attr):
                return getattr(mod, attr)
        raise ValueError(f"No agent in {path}")

    ag_a = load(path_a, f"{name_a}_{seed}_{swap}_a")
    ag_b = load(path_b, f"{name_b}_{seed}_{swap}_b")

    cfg = {"episodeSteps": 720, "seed": seed,
           "townCenterSellInterval": DEFAULT_CC, "townShopSellInterval": DEFAULT_CS}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
    if swap:
        env.run([ag_b, ag_a])
    else:
        env.run([ag_a, ag_b])

    steps = env.steps
    # final rewards mapped back to A/B (not seat)
    if swap:
        ra = _reward_get(steps[-1][1])
        rb = _reward_get(steps[-1][0])
    else:
        ra = _reward_get(steps[-1][0])
        rb = _reward_get(steps[-1][1])

    # telemetry sampled every 24 steps (30 days), mapped to A/B perspective
    money_a, money_b, prices, herd_a, herd_b = [], [], [], [], []
    n = len(steps)
    for t in range(0, n, 24):
        try:
            if swap:
                obs_a = _obs_get(steps[t][1])
                obs_b = _obs_get(steps[t][0])
                idx_a, idx_b = 1, 0
            else:
                obs_a = _obs_get(steps[t][0])
                obs_b = _obs_get(steps[t][1])
                idx_a, idx_b = 0, 1
            farms = obs_a.get("farms", []) or obs_b.get("farms", []) or []
            fa = farms[idx_a] if idx_a < len(farms) else {}
            fb = farms[idx_b] if idx_b < len(farms) else {}
            money_a.append(float(fa.get("money", 0) or 0))
            money_b.append(float(fb.get("money", 0) or 0))
            mkt = obs_a.get("market", {}) or obs_b.get("market", {}) or {}
            pr = mkt.get("prices", {}) or {}
            prices.append({k: pr.get(k, 0) for k in ("MILK", "WOOL", "STRAWBERRY", "WHEAT")})
            herd_a.append(_count_herd(fa.get("tiles", [])))
            herd_b.append(_count_herd(fb.get("tiles", [])))
        except Exception:
            break
    board, bdetail = classify_board(prices)
    div_day = divergence_day(money_a, money_b)
    final_gap_profile = (money_a[-1] - money_b[-1]) if money_a and money_b else (ra - rb)
    return {
        "a": name_a, "b": name_b, "seed": seed, "swap": swap,
        "ra": ra, "rb": rb, "margin": ra - rb,
        "board": board, "bdetail": bdetail,
        "div_day": div_day,
        "money_a": money_a, "money_b": money_b,
        "prices": prices,
        "herd_a": herd_a, "herd_b": herd_b,
    }


def summarize(results):
    from collections import defaultdict
    by_pair = defaultdict(list)
    for r in results:
        by_pair[(r["a"], r["b"])].append(r)
    print("\n" + "=" * 78)
    print("PER-MATCHUP SUMMARY (seat-debiased pairs + crash split)")
    print("=" * 78)
    total_w = total_t = total_l = 0
    for (na, nb), games in sorted(by_pair.items()):
        w = sum(1 for g in games if g["margin"] > 0)
        t = sum(1 for g in games if g["margin"] == 0)
        l = sum(1 for g in games if g["margin"] < 0)
        avg = sum(g["margin"] for g in games) / max(1, len(games))
        crash = [g for g in games if g["board"] in ("MILK_CRASH", "TRIPLE_CRASH", "SOFT_CRASH")]
        crash_avg = (sum(g["margin"] for g in crash) / len(crash)) if crash else 0.0
        norm = [g for g in games if g["board"] == "NORMAL"]
        norm_avg = (sum(g["margin"] for g in norm) / len(norm)) if norm else 0.0
        # per-seed seat-debiased nets + asymmetry flags
        seeds = sorted(set(g["seed"] for g in games))
        asym = []
        for s in seeds:
            pair = [g for g in games if g["seed"] == s]
            if len(pair) == 2:
                m0 = next((g["margin"] for g in pair if not g["swap"]), None)
                m1 = next((g["margin"] for g in pair if g["swap"]), None)
                if m0 is not None and m1 is not None:
                    if (m0 > 0) != (m1 > 0) and m0 != 0 and m1 != 0:
                        asym.append(s)
        divs = [g["div_day"] for g in games if g["div_day"] >= 0]
        div_str = f"{sum(divs)/len(divs):.1f}" if divs else "-"
        print(f"{na} vs {nb:8s} ({len(games):2d}g): {w}W-{t}T-{l}L "
              f"| net {avg:+,.0f}/g | crash {crash_avg:+,.0f} ({len(crash)}g) "
              f"| normal {norm_avg:+,.0f} ({len(norm)}g) | div_day {div_str} "
              f"| asym_seeds {asym or '-'}")
        if nb != na:
            total_w += w
            total_t += t
            total_l += l
    n = total_w + total_t + total_l
    if n:
        print("-" * 78)
        print(f"Competitive total: {total_w}W-{total_t}T-{total_l}L "
              f"({total_w/n*100:.1f}% W, {(total_w+total_t)/n*100:.1f}% non-loss)")
    # board census
    from collections import Counter
    census = Counter(g["board"] for g in results)
    print(f"Board census: {dict(census)}")
    crash_seeds = sorted(set(g["seed"] for g in results if g["board"] in ("MILK_CRASH", "TRIPLE_CRASH")))
    print(f"Crash seeds (pin for regression panel): {crash_seeds or '-'}")
    print("=" * 78)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", default=str(PANEL["v68b"]))
    ap.add_argument("--aname", default="v68b")
    ap.add_argument("--b", default=None, help="single opponent path (default: panel)")
    ap.add_argument("--bname", default=None)
    ap.add_argument("--panel", default="v68a,spar,c95,boatlee",
                    help="comma list from {v68b,v68a,spar,c95,boatlee}")
    ap.add_argument("--seeds", default="0,1,2,3,4,5,6,7")
    ap.add_argument("--quick", action="store_true", help="2 seeds x panel (fast smoke)")
    ap.add_argument("--full", action="store_true", help="alias for default 8-seed panel")
    ap.add_argument("--workers", type=int, default=min(os.cpu_count() or 4, 8))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    seeds = [0, 1] if args.quick else [int(s) for s in args.seeds.split(",") if s.strip() != ""]
    tasks = []
    if args.b:
        bname = args.bname or pathlib.Path(args.b).stem
        for s in seeds:
            for swap in (False, True):
                tasks.append((args.a, args.aname, args.b, bname, s, swap))
    else:
        opponents = [p.strip() for p in args.panel.split(",") if p.strip()]
        for opp in opponents:
            if opp not in PANEL:
                print(f"Unknown panel member {opp}, available: {list(PANEL)}")
                sys.exit(1)
            pb = str(PANEL[opp])
            for s in seeds:
                for swap in (False, True):
                    tasks.append((args.a, args.aname, pb, opp, s, swap))
        # self-mirror sanity (parity check, excluded from competitive total)
        for s in seeds[:4]:
            for swap in (False, True):
                tasks.append((args.a, args.aname, args.a, args.aname, s, swap))

    print(f"=== bench_newarch: {len(tasks)} games, seeds {seeds} ===")
    results = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        for r in ex.map(run_single_game, tasks):
            results.append(r)
            tag = "TIE " if r["margin"] == 0 else ("WIN " if r["margin"] > 0 else "LOSS")
            seat = "S1" if r["swap"] else "S0"
            print(f"[{tag}] {r['a']} vs {r['b']:8s} seed {r['seed']} {seat} "
                  f"${r['ra']:,.0f} vs ${r['rb']:,.0f} "
                  f"{r['margin']:+,.0f} | {r['board']} div_d{r['div_day']}", flush=True)
    summarize(results)
    if args.out:
        with open(args.out, "w") as f:
            json.dump(results, f, indent=1, default=str)
        print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
