<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/banner-light.svg" />
  <img alt="KAGGRICULTURE — Neo-Pharaonic Cyber-Cartouche" src="./.github/assets/banner-dark.svg" width="100%" />
</picture>

<br />

![Python](https://img.shields.io/badge/Python-ML%20Pipeline-0d1017?style=for-the-badge&labelColor=d4a843&logoColor=0d1017&logo=python)
![Data Science](https://img.shields.io/badge/Data%20Science-Tabular%20%26%20Geo-0d1017?style=for-the-badge&labelColor=d4a843&logoColor=0d1017&logo=scikitlearn)
[![Kaggle](https://img.shields.io/badge/Kaggle-Competition-0d1017?style=for-the-badge&labelColor=d4a843&logoColor=0d1017&logo=kaggle)](https://www.kaggle.com/basselashraf)
[![Portfolio](https://img.shields.io/badge/Portfolio-bassel1000.github.io-0d1017?style=for-the-badge&labelColor=d4a843&logoColor=0d1017&logo=google-chrome)](https://bassel1000.github.io/)

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/plaque-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/plaque-light.svg" />
  <img alt="Agricultural machine learning and data science toolkit built for competitive modeling, feature engineering, and geospatial analytics." src="./.github/assets/plaque-dark.svg" width="100%" />
</picture>

<p>
  <a href="#overview"><b>I · Overview</b></a> ·
  <a href="#what-is-kaggriculture"><b>II · What</b></a> ·
  <a href="#competition-progress-v48"><b>III · Competition</b></a> ·
  <a href="#final-release-v89"><b>IV · Final</b></a> ·
  <a href="#validation-philosophy"><b>V · Validation</b></a> ·
  <a href="#quick-start"><b>VI · Quick Start</b></a> ·
  <a href="#repository-map"><b>VII · Repository Map</b></a> ·
  <a href="#attribution-and-license"><b>VIII · Attribution</b></a>
</p>

</div>

<br />

<a id="overview"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-overview-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-overview-light.svg" />
  <img alt="I · Overview" src="./.github/assets/sec-overview-dark.svg" width="100%" />
</picture>

> Competition codebase, research archive, and final agent (**v89**) for Kaggle's **Kaggriculture** AI simulation challenge.

[![Competition: Kaggriculture](https://img.shields.io/badge/Kaggle-Kaggriculture-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/competitions/kaggriculture)
**Final release: v89** · **Submission entrypoint: [`main.py`](main.py)** · **License: Apache-2.0**

<br />

<a id="what-is-kaggriculture"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-what-is-kaggriculture-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-what-is-kaggriculture-light.svg" />
  <img alt="II · What is Kaggriculture?" src="./.github/assets/sec-what-is-kaggriculture-dark.svg" width="100%" />
</picture>

[**Kaggriculture**](https://www.kaggle.com/competitions/kaggriculture) was a featured Kaggle simulation competition (**July 30, 2026 – October 14, 2026**, \$50,000 prize pool, 10,000+ teams; concluded and still open on Kaggle for late submissions and replay exploration).

It is a **two-player, turn-based farming-economy game** spanning **30 in-game days × 24 hours (720 turns total)**:

- **Starting state:** Each player begins with **\$3,000** in bank capital and a partitioned farm grid.
- **Core loop:** Every turn, autonomous agents manage workers (hiring and daily wages), land expansion, crops (planting, watering, weeding, harvesting), livestock (pastures, feed, care, cows/sheep/geese), and a 100-unit storage shed.
- **Shared dynamic market:** Both players buy and sell into the same live market. Heavy supply triggers price gluts (such as milk or wool crashes), creating direct economic interaction, front-running, and counter-play.
- **Win condition:** The agent with the **highest banked cash at turn 720** wins—unsold inventory remaining at the end of day 30 is worth \$0.

<br />

<a id="competition-progress-v48"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-competition-progress-v48-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-competition-progress-v48-light.svg" />
  <img alt="III · Competition Progress (v48 v89)" src="./.github/assets/sec-competition-progress-v48-dark.svg" width="100%" />
</picture>

This repository preserves the full arc of our work across the competition—not just the final `v89` submission, but the iterative engineering, architectural pivots, live replay forensics, and ablations that got us there (all preserved in [`Archive/`](Archive/), [`scripts/`](scripts/), and [`docs/`](docs/)).

### Evolution by Phase

| Phase | Versions | Strategy & Key Work | Outcome & Lessons |
| --- | --- | --- | --- |
| **1. Hybrid Math & Schedule Anchors** | `v48`–`v56` | Dual 720-step anchors (`v48`–`v49`) evolved into ROI-derived hybrid math (`v50`–`v53`): Lugovoy field schedule + exact price integrals, demand-drain forecasting, continuous clone detection, debt tracking, and dynamic cash reservation. `v54`–`v56` upgraded to an 11-cow Stanislav economic core with synchronous step protocols and endgame liquidation. | Established exact market-math execution and seat-safe state tracking; proved deterministic endgame liquidation. |
| **2. Multi-Route Meta & Stanislav Titan** | `v57`–`v69` | Built a multi-route meta agent (`v57`–`v62`) with elasticity liquidation, seat-1 front-running, terminal hand flushes, and low-EV fertilizer suppression. Streamlined into the single-file Stanislav Titan (`v63`–`v68b`) with shed-cap triage and sheep substitution. | `v63` peaked around **1625 Elo**; `v64`–`v69` hit a structural plateau (~1168–1397 Elo) against sheep-heavy opponents on milk-crash boards. |
| **3. Clean-Sheet Reactive Exploration** | `v70` (`NEWARCH`) | Zero-schedule reactive agent (`Archive/build/main_v70proto.py`, documented in [`docs/NEWARCH.md`](docs/NEWARCH.md)) driven purely by live prices, shop mix, and combined-herd supply caps, paired with a board-classifying telemetry harness (`scripts/bench_newarch.py`). | Exposed the exact mechanics of shed-pinning, self-crashing market dumps, and milk-crash boards (`NORMAL`/`SOFT`/`MILK_CRASH`/`TRIPLE_CRASH`). |
| **4. Shop-Routed Portfolio Frontier** | `v72`–`v80` | Adopted a shop-routed schedule/portfolio baseline (`v72`–`v73`, 24–0 local panel with exact mirror ties), then hardened it from live loss forensics: opening cash-flow (`v74`), day-1 hires (`v75`), crash-feed survival (`v76`), wool-pressure handling (`v77`), price-adaptive portfolio & staged front-running (`v78`), market execution (`v79`), and herd adaptivity (`v80`). | Eliminated early-game cash/feed collapses and built a repeatable forensic loop from downloaded Kaggle replays. |
| **5. Frontier Base & Reactive Wrappers** | `v81`–`v86` | Adopted the Sept-22 frontier baseline (`v81`, provenance in [`build/frontier_provenance.txt`](build/frontier_provenance.txt)) and layered targeted wrappers: reactive herd-matching (`v82`), feed-rescue heartbeat + wheat floor (`v83`), late-tomato gate fix (`v84`), financed quantity-matching expansion (`v85`), and terminal fertilizer liquidation (`v86`). | Closed persistent herd/composition deficits and recovered late-game cash while keeping the proven schedule core intact. |
| **6. Seat-1 Step Forensics & Final Release** | `v87`–`v89` | Live replay forensics ([`docs/V87_FORENSICS.md`](docs/V87_FORENSICS.md)) uncovered that the Kaggle server omitted `observation["step"]` for seat 1, silently disabling step-gated logic on half of all games. `v87` added a `day * 24 + hour` shim; `v88` normalized `step` at the true entrypoint and tested a pasture ramp; `v89` kept full normalization and reverted the ramp. | Live `v88` data (97 games, 50W–46L, −\$3.3k/game in final 30 games; pre-ship ramp ablation −\$55k) showed the ramp burned 27–30 worker actions/game. **`v89`** kept the verified seat-1 fix and removed the regression. |

For deeper technical notes on specific phases, see:
- [`docs/VERSION_HISTORY.md`](docs/VERSION_HISTORY.md) — release decision log and evidence separation (local vs. live)
- [`docs/NEWARCH.md`](docs/NEWARCH.md) — clean-sheet reactive architecture design and iteration log
- [`docs/V87_FORENSICS.md`](docs/V87_FORENSICS.md) — replay-level diagnosis of the seat-1 step and capacity failures

<br />

<a id="final-release-v89"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-final-release-v89-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-final-release-v89-light.svg" />
  <img alt="IV · Final Release (v89)" src="./.github/assets/sec-final-release-v89-dark.svg" width="100%" />
</picture>

[`main.py`](main.py) is the final single-file Kaggle submission artifact. It exports `agent`, `kaggle_submission_agent`, and `_kaggle_submission_entrypoint` pointing to the `v89` callable:

1. **Full seat-1 step normalization:** derives `observation["step"] = day * 24 + hour` whenever the server omits or invalidates `step` (preserving valid server-supplied values).
2. **Verified delta discipline:** disables the regressive `v88` automatic pasture ramp (`_V89_PASTURE_ON = False`) and restores the `v87` loose expansion-space gate so deficit-board expansion stays active.

<br />

<a id="validation-philosophy"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-validation-philosophy-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-validation-philosophy-light.svg" />
  <img alt="V · Validation Philosophy" src="./.github/assets/sec-validation-philosophy-dark.svg" width="100%" />
</picture>

Local score alone was never treated as proof. Throughout the competition, candidate versions were evaluated with:

- **Seat-debiased panels:** both seats played for every pairing to expose seat-0 vs. seat-1 asymmetry.
- **Replay forensics:** step-by-step diffing of live Kaggle losses to locate the first economic divergence (`scripts/inspect_*`, `scripts/trace_*`, `scripts/dissect_*`).
- **Targeted synthetic checks:** regression tests targeting the exact bug or edge case being changed.
- **Honest reversions:** live-only regressions (such as `v88`'s pasture ramp) were reverted and documented rather than masked.

<br />

<a id="quick-start"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-quick-start-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-quick-start-light.svg" />
  <img alt="VI · Quick Start" src="./.github/assets/sec-quick-start-dark.svg" width="100%" />
</picture>

```bash
python -m pip install -r requirements.txt
python -m py_compile main.py
python scripts/build_v89.py
```

`scripts/build_v89.py` regenerates `build/main_v89.py` from the frozen `v88` parent artifact and runs static and synthetic verification checks.

<br />

<a id="repository-map"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-repository-map-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-repository-map-light.svg" />
  <img alt="VII · Repository Map" src="./.github/assets/sec-repository-map-dark.svg" width="100%" />
</picture>

```text
main.py                   Final v89 Kaggle submission artifact
scripts/                  ~190 build, submit, benchmark, replay-forensic, and diagnostic scripts
Archive/                  Full historical progression (v48–v87 agents, builders, scripts, benchmarks)
docs/VERSION_HISTORY.md   Release-by-release progress and evidence
docs/V87_FORENSICS.md     Replay forensics behind the v87/v88/v89 work
docs/NEWARCH.md           Clean-sheet reactive architecture (v70+) design notes
build/                    Current build outputs, prototypes, and frontier provenance/notebook
shoprouter/               Shop-router exploration notebook and action extractor
rivals/                   Benchmark opponents, schedules, A/B variants, and Elo monitor
```

Only bulky generated archives (`*.tar.gz`, `*.zip`), raw replay dumps (`replays/`, `rivals/replays*/`, `rivals/episodes/`), datasets, credentials, and local virtual environments are ignored.

<br />

<a id="attribution-and-license"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/sec-attribution-and-license-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./.github/assets/sec-attribution-and-license-light.svg" />
  <img alt="VIII · Attribution and License" src="./.github/assets/sec-attribution-and-license-dark.svg" width="100%" />
</picture>

The agent is an Apache-2.0 derivative that preserves the relevant upstream attribution notices inline in [`main.py`](main.py) and [`build/frontier_provenance.txt`](build/frontier_provenance.txt). See [`LICENSE.txt`](LICENSE.txt) for the full license text.

<br />

<div align="center">

<a href="https://bassel1000.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./.github/assets/footer-light.svg" />
    <img alt="Crafted in Egypt · bassel1000.github.io" src="./.github/assets/footer-dark.svg" width="100%" />
  </picture>
</a>

</div>
