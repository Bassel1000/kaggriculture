"""Submit v72 Shop-0 transplant (Sept-9 frontier rung) to Kaggle."""
import os
import shutil
import time
import importlib.util
from kaggle.api.kaggle_api_extended import KaggleApi
import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
main_path = os.path.join(ROOT, "build", "main_v72shop0.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v72.tar.gz")
message = "v72: Sept-9 frontier transplant (8C/6S+3G, melon12, wheat163, straw33, carrot31) + weed-repair/wheat-guard; 8/8 mirror ties, 24-0 local vs panel"

assert os.path.exists(submission_tar), "tarball missing -- run build_v72.py first"
print("Verifying v72 entrypoint...")
spec = importlib.util.spec_from_file_location("v72_check", main_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10
print("Smoke passed.")

print(f"Promoting {main_path} -> {live_main}...")
shutil.copyfile(main_path, live_main)
print("Promoted.")

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()
print("Authenticated.")

print(f"Submitting {submission_tar}...")
api.competition_submit(submission_tar, message, competition)
print("Sent. Polling status...")
for attempt in range(30):
    time.sleep(6)
    subs = api.competition_submissions(competition)
    if not subs:
        continue
    latest = subs[0]
    print(f"Attempt {attempt+1}: Ref={latest.ref} | Status={latest.status} | {str(latest.description)[:80]}")
    if str(latest.status).endswith("COMPLETE") or str(latest.status).endswith("SUCCESS"):
        print("\nSUCCESS: v72 COMPLETE and active!")
        break
    elif str(latest.status).endswith("ERROR") or str(latest.status).endswith("FAILED"):
        print(f"\nFAILED: {latest.error_description}")
        raise SystemExit(1)
