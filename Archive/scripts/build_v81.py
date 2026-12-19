"""Transplant Sept-22 frontier agent as v81 (v72 playbook).

Source: prvsiyan/kaggriculture-frontier-the-soil-remembers-rain (public
Kaggle notebook, pulled 2026-09-24). Same yhay81 Shop-Router-0909 lineage as
our stack, developed through 2026-09-22 with 448-1008-game holdouts:
sale-lookahead-4, seed hedge, queue compaction, final SELL-block ordering,
financed sheep/geese expansion (17S/5G endogenous herds).

Local evidence (pinned engine 1.32.7, seat-debiased):
- frontier vs v80: +$16,308, 16-0 (both seats)
- frontier vs v79: +$24,601, 8-0
- frontier vs c95: +$42,655, 8-0; vs spar: +$59,452, 8-0
- frontier mirror: deterministic re-runs (111379 avg, 1-1-2 seat-divergent
  reactive design, reproducible)

Transplant is byte-identical except a 2-line appended alias providing our
third entrypoint name (their file already ends with 2-arg agent +
kaggle_submission_agent, the exact file they submit per their notebook).
Public code fair game per competition discussion #737788/#738837; their
credits/notices retained verbatim inside the file.
"""
import importlib.util
import os
import shutil
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r'C:\Users\basse\AppData\Local\Temp\opencode\frontier_agent.py'
OUT = os.path.join(ROOT, "build", "main_v81.py")
TAR = os.path.join(ROOT, "build", "submission_v81.tar.gz")
PROVENANCE = os.path.join(ROOT, "build", "frontier_provenance.txt")

ALIAS = ('\n\n# v81 transplant alias (our submitter convention; the file already\n'
         '# ends with 2-arg agent/kaggle_submission_agent which Kaggle calls).\n'
         '_kaggle_submission_entrypoint = kaggle_submission_agent\n')

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")
assert 'kaggle_submission_agent = _final_sell_block_reorder_entrypoint' in src
assert '_kaggle_submission_entrypoint' not in src
out = src + ALIAS

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

with open(PROVENANCE, "w", encoding="utf-8") as f:
    f.write("v81 source: prvsiyan/kaggriculture-frontier-the-soil-remembers-rain\n")
    f.write("Pulled: 2026-09-24 via Kaggle API kernels_pull.\n")
    f.write("Upstream credits (from notebook cell 18): yhay81 Shop Router 0909 "
            "(13 plans), haideptry public source, aurax7 Reactive Router v2, "
            "tetsutani Market Smart Farming, Evgen Dvorkin notebook.\n")
    f.write("Delta vs upstream: appended 2-line _kaggle_submission_entrypoint "
            "alias only.\n")

print("Verifying v81 entrypoints...")
spec = importlib.util.spec_from_file_location("v81_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None
assert mod._kaggle_submission_entrypoint(o, None)["market"] is not None
print("Smoke passed (1-arg, 2-arg, alias entrypoints).")

print("Packaging {}...".format(TAR))
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print("OK {} ({:,} bytes)".format(TAR, os.path.getsize(TAR)))

shutil.copyfile(
    r'C:\Users\basse\AppData\Local\Temp\opencode\frontier'
    r'\kaggriculture-frontier-the-soil-remembers-rain.ipynb',
    os.path.join(ROOT, "build", "frontier_source.ipynb"))
print("Provenance saved.")
