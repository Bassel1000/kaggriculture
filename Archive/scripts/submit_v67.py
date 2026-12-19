"""Package and submit v67 Grandmaster Titan to Kaggle competition."""
import os
import sys
import tarfile
import time
import importlib.util
from kaggle.api.kaggle_api_extended import KaggleApi
import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
main_path = os.path.join(ROOT, "build", "main_v67.py")
submission_tar = os.path.join(ROOT, "build", "submission_v67.tar.gz")
message = "v67: Grandmaster Titan — Neg-EV Cow Feed Skip (escape-proof) + Price-Gated Terminal Fragile Pass + Starvation-Proof Feed Gate + Clone-Gated Surge"

# 1. Verification of code entrypoints
print("Verifying v67 entrypoint in kaggle_environments...")
spec = importlib.util.spec_from_file_location("v67_check", main_path)
v67_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v67_mod)
assert hasattr(v67_mod, "agent"), "Missing agent in main_v67.py"
assert hasattr(v67_mod, "kaggle_submission_agent"), "Missing kaggle_submission_agent in main_v67.py"

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=True)
env.run([v67_mod.agent, v67_mod.agent])
assert len(env.steps) >= 10, "Failed 10-step smoke simulation"
print("Verification passed! Smoke simulation ran cleanly.")

# 2. Package tar.gz
print(f"Packaging {submission_tar}...")
with tarfile.open(submission_tar, "w:gz") as tar:
    tar.add(main_path, arcname="main.py")
print(f"Successfully packaged {submission_tar} ({os.path.getsize(submission_tar):,} bytes)")

# 3. Authenticate Kaggle API
token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()
print("Kaggle API authenticated successfully.")

# 4. Submit
print(f"Submitting {submission_tar} to {competition}...")
api.competition_submit(submission_tar, message, competition)
print("Submission command sent successfully!")

# 5. Poll for completion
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
