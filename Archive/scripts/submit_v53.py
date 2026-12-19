import os, sys, time
from kaggle.api.kaggle_api_extended import KaggleApi

# Ensure Kaggle credentials
token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

competition = "kaggriculture"
file_path = "build/submission_v53.tar.gz"
message = "v53: Lugovoy field + clean per-seat state + continuous clone detection + revenue slot ranking + debt tracking + dynamic reservation"

print(f"Submitting {file_path} to {competition}...")
api.competition_submit(file_path, message, competition)
print("Submission command executed successfully!")

# Wait and check submissions
time.sleep(6)
subs = api.competition_submissions(competition)
print("\nRecent Submissions:")
for s in subs[:6]:
    print(f"  ID: {s.id} | Date: {s.date} | Status: {s.status} | Description: {s.description}")
