import os
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

# v73 worst ladder blowouts + one archive-replay big loss (largest negatives)
target_eids = [
    108711579,  # -134,777 (worst)
    108436124,  # -135,674 (worst, early window)
    108705917,  # -110,448
    108606236,  # -116,982
    108374417,  # -109,183
    108473562,  # -100,285
    108476447,  # -94,112
    108544058,  # -60,124
    108847272,  # -67,444
    108258128,  # -38,364 (close-ish mid band)
]

os.makedirs("rivals/replays/v73", exist_ok=True)

for eid in target_eids:
    target = f"rivals/replays/v73/episode-{eid}-replay.json"
    if os.path.exists(target):
        print(f"Already exists: {eid}")
        continue
    print(f"Downloading replay {eid}...")
    try:
        api.competition_episode_replay(eid, path="rivals/replays/v73")
        print(f"Downloaded {eid}")
    except Exception as ex:
        print(f"Failed {eid}: {ex}")
