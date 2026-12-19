import os, sys, time
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
file_path = os.path.join(ROOT, "build", "submission_v61.tar.gz")
message = "v61: Zero-Loss Chaser — 712 Harvest-Flush + 714/715 Symmetric Fragile Front-Run + Dollar-Impact Liquidation (no weed patch)"

# Always re-package to ensure archive matches build/main.py (verified v61)
import tarfile
main_path = os.path.join(ROOT, "build", "main.py")
with tarfile.open(file_path, "w:gz") as tar:
    tar.add(main_path, arcname="main.py")
print(f"Packaged {file_path} from build/main.py")

print(f"Submitting {file_path} to {competition}...")
api.competition_submit(file_path, message, competition)
print("Submission command executed successfully!")

time.sleep(6)
subs = api.competition_submissions(competition)
print("\nRecent Submissions:")
for s in subs[:6]:
    print(f"  Ref: {s.ref} | Date: {s.date} | Status: {s.status} | Description: {s.description}")
