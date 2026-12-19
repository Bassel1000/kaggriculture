import os, sys, time
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
file_path = os.path.join(ROOT, "build", "submission_v58.tar.gz")
message = "v58: Elite Multi-Route Precision Meta Agent — clean opener gate + Munib Rank 58 primary engine + Seat 1 sync + dynamic gross-revenue terminal liquidation"

if not os.path.exists(file_path):
    raise FileNotFoundError(f"Submission archive not found: {file_path}. Run scripts/build_v58.py first!")

print(f"Submitting {file_path} to {competition}...")
api.competition_submit(file_path, message, competition)
print("Submission command executed successfully!")

time.sleep(6)
subs = api.competition_submissions(competition)
print("\nRecent Submissions:")
for s in subs[:6]:
    print(f"  Ref: {s.ref} | Date: {s.date} | Status: {s.status} | Description: {s.description}")
