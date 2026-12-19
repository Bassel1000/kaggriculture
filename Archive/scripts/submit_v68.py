"""Package and submit v68 Grandmaster Titan (Shed-Cap Triage) to Kaggle competition."""
import os
import sys
import tarfile
import time
import importlib.util
import shutil
from kaggle.api.kaggle_api_extended import KaggleApi
import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
main_path = os.path.join(ROOT, "build", "main_v68.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v68.tar.gz")
message = "v68: Grandmaster Titan — Shed-Cap Triage (clone-gated, additive) + Neg-EV Cow Feed Skip + Price-Gated Terminal + Starvation-Proof Feed Gate + Clone-Gated Surge"

# 1. Verification of code entrypoints
print("Verifying v68 entrypoint in kaggle_environments...")
spec = importlib.util.spec_from_file_location("v68_check", main_path)
v68_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v68_mod)
assert hasattr(v68_mod, "agent"), "Missing agent in main_v68.py"
assert hasattr(v68_mod, "kaggle_submission_agent"), "Missing kaggle_submission_agent in main_v68.py"

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=True)
env.run([v68_mod.agent, v68_mod.agent])
assert len(env.steps) >= 10, "Failed 10-step smoke simulation"
print("Verification passed! Smoke simulation ran cleanly.")

# 2. Promote v68 to live build/main.py (agent.py entrypoint follows it)
print(f"Promoting {main_path} -> {live_main}...")
shutil.copyfile(main_path, live_main)
print("Promoted.")

# 3. Package tar.gz
print(f"Packaging {submission_tar}...")
with tarfile.open(submission_tar, "w:gz") as tar:
    tar.add(main_path, arcname="main.py")
print(f"Successfully packaged {submission_tar} ({os.path.getsize(submission_tar):,} bytes)")

# 4. Authenticate Kaggle API
token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()
print("Kaggle API authenticated successfully.")

# 5. Submit
print(f"Submitting {submission_tar} to {competition}...")
api.competition_submit(submission_tar, message, competition)
print("Submission command sent successfully!")

# 6. Poll for completion
print("Polling submission status...")
for attempt in range(25):
    time.sleep(6)
    subs = api.competition_submissions(competition)
    if not subs:
        continue
    latest = subs[0]
    print(f"Attempt {attempt+1}: Ref={latest.ref} | Status={latest.status} | Message={latest.description}")
    if str(latest.status).endswith("COMPLETE") or str(latest.status).endswith("SUCCESS"):
        print("\nSUCCESS: Submission is COMPLETE and active on the leaderboard!")
        break
    elif str(latest.status).endswith("ERROR") or str(latest.status).endswith("FAILED"):
        print(f"\nERROR: Submission failed with error: {latest.error_description}")
        sys.exit(1)
