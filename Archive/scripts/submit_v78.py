"""Submit v78 price-adaptive portfolio to Kaggle."""
import os
import shutil
import time
import importlib.util
from kaggle.api.kaggle_api_extended import KaggleApi
import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
main_path = os.path.join(ROOT, "build", "main_v78.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v78.tar.gz")
message = ("v78: price-adaptive continuation router (11-14 sheep on wool booms) + "
           "clone-gated staged front-running (steps 672-712) on v77 stack")

assert os.path.exists(submission_tar), "tarball missing -- rebuild first"
print("Verifying v78 entrypoints...")
spec = importlib.util.spec_from_file_location("v78_check", main_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 10, "seed": 0}, debug=False)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

# server-style 2-arg entrypoint must not throw
o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None
print("Smoke passed (incl. 2-arg server entrypoint).")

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
for attempt in range(60):
    time.sleep(10)
    subs = api.competition_submissions(competition)
    if not subs:
        continue
    latest = subs[0]
    print(f"Attempt {attempt+1}: Ref={latest.ref} | Status={latest.status}", flush=True)
    if str(latest.status).endswith("COMPLETE") or str(latest.status).endswith("SUCCESS"):
        print("\nSUCCESS: v78 COMPLETE and active!")
        break
    elif str(latest.status).endswith("ERROR") or str(latest.status).endswith("FAILED"):
        print(f"\nFAILED: {latest.error_description}")
        raise SystemExit(1)
