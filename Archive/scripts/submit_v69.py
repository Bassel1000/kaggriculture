"""Package and submit v69 Grandmaster Titan (Triage + Sheep-Sub gate) to Kaggle."""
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
main_path = os.path.join(ROOT, "build", "main_v68b.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v69.tar.gz")
message = "v69: Grandmaster Titan — Sheep-Sub meta-copy gate (opp-herd-gated last-buy COW->SHEEP) + Shed-Cap Triage + Neg-EV Cow Feed Skip + Price-Gated Terminal"

print("Verifying v69 entrypoint in kaggle_environments...")
spec = importlib.util.spec_from_file_location("v69_check", main_path)
v69_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v69_mod)
assert hasattr(v69_mod, "agent"), "Missing agent in main_v68b.py"
assert hasattr(v69_mod, "kaggle_submission_agent"), "Missing kaggle_submission_agent in main_v68b.py"

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=True)
env.run([v69_mod.agent, v69_mod.agent])
assert len(env.steps) >= 10, "Failed 10-step smoke simulation"
print("Verification passed! Smoke simulation ran cleanly.")

print(f"Promoting {main_path} -> {live_main}...")
shutil.copyfile(main_path, live_main)
print("Promoted.")

print(f"Packaging {submission_tar}...")
with tarfile.open(submission_tar, "w:gz") as tar:
    tar.add(main_path, arcname="main.py")
print(f"Successfully packaged {submission_tar} ({os.path.getsize(submission_tar):,} bytes)")

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()
print("Kaggle API authenticated successfully.")

print(f"Submitting {submission_tar} to {competition}...")
api.competition_submit(submission_tar, message, competition)
print("Submission command sent successfully!")

print("Polling submission status...")
for attempt in range(30):
    time.sleep(6)
    subs = api.competition_submissions(competition)
    if not subs:
        continue
    latest = subs[0]
    print(f"Attempt {attempt+1}: Ref={latest.ref} | Status={latest.status} | Message={str(latest.description)[:80]}")
    if str(latest.status).endswith("COMPLETE") or str(latest.status).endswith("SUCCESS"):
        print("\nSUCCESS: Submission is COMPLETE and active on the leaderboard!")
        break
    elif str(latest.status).endswith("ERROR") or str(latest.status).endswith("FAILED"):
        print(f"\nERROR: Submission failed with error: {latest.error_description}")
        sys.exit(1)
