# NEWARCH (v70+) — Clean-Sheet Reactive Agent

## Why: the 1300-Elo wall is structural
- v63 peaked 1625; v64–v69 plateau 1168–1397. Forensics (STATE.md): every
  beater is sheep-heavy (5–8C/9–12S) on milk-crash boards (milk $1 by d20,
  wool $190–250). Gap opens d15–20 ($20–38k herd gap); wrappers add ~$1k.
- Incumbent = Stanislav 8C/4S 720-step compressed route + 60 versions of
  wrappers. No delta under ~$20k EV can close a composition gap.
- Decision (user): full clean-sheet reactive, mirror-tie equity sacrificed.

## Architecture (zero schedule bytes — every decision from live obs)
`build/main_v70proto.py` (~700 lines, single file, `agent(obs)` entry):
- **Scout** (`_decide_target`, lock d6–10): herd target from live milk/wool
  prices + shop mix (YARN_STORE count), NOT opp heads (drain differs per
  product). Supply caps keep COMBINED herd under the glut knee
  (cows ≤ 15−opp_cows, floor 4; sheep ≤ 9−opp_sheep, floor 3).
- **Field** (`_unit_op`, decentralized greedy/unit): FEED survival >
  urgent-WATER > HARVEST > WATER > CARE > PLACE/PICKUP chain >
  BUILD_PASTURE > PLANT wheat > ferry/DROP. Nearest-unclaimed-tile.
- **Crops**: wheat-only MVP (feed + crash-proof cash, log-glut 0.2).
- **Market** (`_market_orders`, sells-first): price gates when comfortable
  (milk≥40, wool≥120, fert≥30); shed-pressure dump (≥75) regardless of
  price ($1 sale beats $0 EOD discard); momentum dump only when the
  OPPONENT is the whale (else trickle — v39 law); feed-buffer wheat buys;
  fib-aware hires (core crew of 6 nearly guaranteed, tail cash-gated);
  NE/SW land on cash+need; full terminal dump d29+.
- **Invariants**: 2-miss starvation/weed rule → survival first; shed cap 100
  (never pin: dump at 75, stop fert collect at 80); ≤10 market orders;
  <1s/turn (O(tiles+units)).

## Harness: `scripts/bench_newarch.py`
Beyond `bench_v68b.py` (final $ only): per-day money/herd/price telemetry,
board classification (NORMAL/SOFT/MILK/TRIPLE_CRASH), seat-debiased pair
nets + asymmetry flags, crash-split margins, divergence-day, JSON dump.
- Local crash seeds pinned: **[3, 5, 7]** (MILK_CRASH). v68b baseline: edge
  shrinks on crash boards (+$1.5k vs c95 crash vs +$6.3k normal).
- `scripts/debug_v70.py` (vs pass) / `debug_v70_vs.py` (vs panel, herd+shed
  per day) / `debug_v70_steps.py`, `debug_v70_unit.py` (op-level traces).

## Iteration log (each root-caused via traces, seed-0 driven)
1. `tuple(x,y)` TypeError in `_is_shed_adj` → always-False → total
   paralysis ($397). Fix: tuple literal.
2. Pasture-build loop `break` on first occupied → 1-pasture deadlock
   (animals rotted in shed). Fix: scan all spots.
3. Animal buys without empty pasture → cash trapped in shed livestock.
   Fix: buy only with empty pasture + starter cap (≤4 pre-d8) + wheat gate.
4. Absolute price gates (milk≥40/wool≥120) on structural gluts → shed
   pinned 88/100 → EOD discards wheat → death spiral ($3.6k). Fix:
   pressure dump at 75 + fert-collect cap at 80.
5. Copy-the-meta scout (opp sheep → build sheep) → 12 sheep crashed wool
   to $1. Fix: price/shop-driven scout + combined-herd supply caps.
6. Trickle-selling into a 237→$1 slide. Fix: momentum dump, but ONLY when
   opp is the whale (own dumps self-crash vs pass: $65k→$34k lesson).
7. Feed-base hard lockout → herd 3 weeks late. Fix: starter cap instead.
8. Hiring: 5 hands stalled work; 13 idle hands burned $300+/day fib.
   Fix: scale 2+(n+1)/2+wheat/5, cap 10; floor gates tail only (no h0 days).
9. Wheat churn misread as failure — it is one-time harvest rotation
   (correct); steady state ~5–7 of 15 spots.

## Honest status (2026-09-11, `bench_v70proto_full.json`, 72 games)
- Proto avg: $22–29k (mirror $34k; beats pass ~$34k vs $3k).
- vs panel: **0W–0T–64L**, −$97k…−$113k/game. Divergence day **10–11**
  (early engine gap, NOT the v68b d15–20 wall — different failure).
- Works: feeding (no escapes), build/place chains, price-driven herd
  (4,5)→(7,5) by board, shed discipline (tot ≤31), terminal dump.
- Gap drivers, in EV order:
  1. **No cash crop**: opp's engine on normal boards is strawberry
     (st $288 late). Wheat+9 animals caps ~$25–35k. Needs strawberry
     subsystem (timed burst: 10d grow, yield q2d ×4, fert+water → ×2,
     replant waves) + FERTILIZE ops (currently never used).
  2. **Labor scale**: 7 hands vs Stan 10–15/d; CARE-fertilizer loop missing
     (free yield bonus + fert income).
  3. **Mirror determinism**: self-play coin-flip ±$7k (seat noise) vs
     Stan's exact $0 ties. Must fix before any submit (or accept variance).
  4. Crash-board sheep logic (the actual Elo wall) still unvalidated —
     needs seeds 3/5/7 once the engine is competitive on normal boards.

## Showdown: v70b (strawberry) vs v70c (labor) vs proto (2026-09-11)
`bench_show_{proto,v70b,v70c,bvc}.json`, seeds {0,3,5} x {v68b,c95,spar}:
- W/L: ALL 0-18 vs panel. Nets: proto −94k…−119k; v70b −102k…−130k;
  v70c −106k…−138k. B-vs-C direct: 2W-4L −$714 (noise tie).
- Absolute income (the subtler story): v70b scores a FLAT ~$36k vs every
  opponent (35.7/36.6/35.7k); proto is volatile $20–38k; v70c $19–37k.
  Strawberry income is opponent-decoupled (orthogonal to contested
  milk/wool) — higher floor, lower ceiling at current scale.
- Mechanism (both tracks): div day stays 10–11. Straw land/seeds and fert
  fetch-trips TAX the early game that decides H2H; payoffs land d18+,
  after the game is decided. Productive vs pass (+13% C, +28% B), -EV H2H.
- Bugs found & fixed: `len(_unlocked(farm))` 1-arg TypeError (seeds never
  bought); straw_latch×floor interplay (seeds past plant window);
  UnboundLocalError straw_on (full-freeze game); pasture stampede (9 by d2,
  shared fix in all 3); agent-stdout is swallowed by the runner (trace via
  parent-side collection, not prints in callbacks).
- Verdict: keep B's strawberry system on the main line (mechanically proven
  full lifecycle, raises floor); park C's wheat-fertilize (gated off —
  early labor better spent); next binding constraint is the EARLY engine
  (herd+wheat scale by d10 at lower cost), then re-scale B's waves.
- Mirror parity: exact $0 ties IMPOSSIBLE (engine weed RNG is
  seat-asymmetric under identical play — proven with PASS mirrors). Best
  seen: v70c 2W-2T-2L self-play. Target <±2%, not $0.

## BREAKTHROUGH 2026-09-11: re-clone the current rung (v72)
Meta research (agent-reach Exa + Kaggle discussion #739273 + #734412):
- Ladder, not RPS: 14 public impls, no cycles; newer beats older 86/91;
  rank tracks final money. Top-10% by cloning the current rung; top teams
  ship NEW economies from runtime agents. Deadline Sept 30 (~19d left).
- Frontier arch (boatlee V21 2797, yhay81 shop-router-0909 Sept 9):
  PORTFOLIO of full schedules + shop-tuple routing (yarn-keyed!) + tells.
- Microeconomics (#734412): fertilizer ≈$2.9k/animal-season (3x the named
  product, flows even unfed); strawberry "best to sell, mediocre to grow"
  (first 15 tiles all cows/sheep); MELON: 6 tiles +$11.7k over carrot,
  72 sold into 30-sink, closes $232 (uncontested sink!); 1.32.7 carrot
  below_target 0.20→1.00; wool drain ZERO in 34% of seasons (coin flip);
  walking floor ~33% of turns even compact.
- Fresh replays (our v69 games TODAY): beaters run 6C/10S + 29 straw +
  melon + carrot; winners sell melon 66-72 + straw 250-290 + fert 300-2900.
- yhay81's 13 plans digested: plan 0 (default ~77% boards) = 8C/6S+3 GEESE
  + melon 12 + wheat 163 + straw 33 + carrot 31, 260 hires. Plan 12
  (yarn+yarn) = 4C/14S + straw 44. Geese (egg glut-immune) back on menu.
- Affriza transplant (this morning's beater) went 0-8 vs v69live locally:
  single traces embed anti-victim reactions (strawman) — transplant the
  newest PUBLIC program, not one lucky trace.
- v72 = plan-0 transplant + our wrapper. Bench: 8/8 exact mirror ties;
  24-0 vs panel (+$18k v69live: +$24k crash/+$12k normal, +$27k c95,
  +$47k spar). Gap opens by d10 (early wheat scale), holds on crash
  (wool $233 + 6 sheep while opp milk dies $1). Packaged
  `build/submission_v72.tar.gz`, NOT submitted (needs approval: replaces
  a tracked slot).
- Trail: plan 1 (yarn continuation 6C/10S), full 13-plan SHOP_PLANS
  selector (yarn-keyed table extracted), melon-native v70b, carrot-d26
  lottery (+$300), RL (diffmap repo — too big for 19d, parked).

## Roadmap
- Submit v72 (user approval) → monitor convergence.
- v73: 13-plan shop-selector portfolio (plan 0 default + yarn plans).
- v70d: early-engine cost on the reactive line (kept as second slot
  experiment).
- Trail: plan 1 (yarn continuation 6C/10S), full 13-plan SHOP_PLANS
  selector (yarn-keyed table extracted), melon-native v70b, carrot-d26
  lottery (+$300), RL (diffmap repo — too big for 19d, parked).
- Submit criteria: beats v68b seat-debiased on normal boards AND beats
  sheep-spar on crash seeds. Do NOT submit before both hold.
