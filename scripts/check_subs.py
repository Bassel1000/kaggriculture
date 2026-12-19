import os
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

subs = api.competition_submissions("kaggriculture")
print(f"Total submissions retrieved: {len(subs)}")
for s in subs[:8]:
    # inspect all attributes of submission object
    ref = getattr(s, 'ref', getattr(s, 'submissionId', 'N/A'))
    date = getattr(s, 'date', 'N/A')
    status = getattr(s, 'status', 'N/A')
    desc = getattr(s, 'description', 'N/A')
    print(f"Ref: {ref} | Date: {date} | Status: {status} | Description: {desc}")
