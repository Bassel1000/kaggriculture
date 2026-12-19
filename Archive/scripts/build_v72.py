"""Package v72 Shop-0 transplant (Sept-9 frontier rung) for submission.

Source: yhay81 shop-router-0909 plan 0 (8C/6S+3G, melon 12, straw 33,
carrot 31, wheat 163, 260 hires) reconstructed from the Sept-9 notebook
payload (actions.json), embedded via the standard wrapper (hand-align,
weed-repair, wheat-guard; no liquidate) + Kaggle entrypoints.

Bench: 8/8 exact mirror ties; 24-0 vs panel (+$18k vs v69live, +$27k c95,
+$47k spar). See docs/NEWARCH.md breakthrough section.
Does NOT submit -- run scripts/submit_v72.py after user approval.
"""
import os
import shutil
import tarfile
import importlib.util

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
main_path = os.path.join(ROOT, "build", "main_v72shop0.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v72.tar.gz")

print("Verifying v72 entrypoint...")
spec = importlib.util.spec_from_file_location("v72_check", main_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent"), "missing agent"
assert hasattr(mod, "kaggle_submission_agent"), "missing kaggle_submission_agent"

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10, "smoke failed"
print("Smoke passed.")

print(f"Packaging {submission_tar}...")
with tarfile.open(submission_tar, "w:gz") as tar:
    tar.add(main_path, arcname="main.py")
print(f"OK {submission_tar} ({os.path.getsize(submission_tar):,} bytes)")
print("NOTE: build/main.py untouched. Submit via scripts/submit_v72.py (needs approval).")
