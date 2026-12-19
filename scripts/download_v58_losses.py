import os
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

loss_eids = [105155262, 105156124, 105152607, 105158740, 105154072, 105167373, 105214042]
os.makedirs("rivals/replays/v58", exist_ok=True)

for eid in loss_eids:
    target = f"rivals/replays/v58/episode-{eid}-replay.json"
    if not os.path.exists(target):
        print(f"Downloading replay {eid}...")
        try:
            api.competition_episode_replay(eid, path="rivals/replays/v58")
            print(f"Downloaded {eid}")
        except Exception as ex:
            print(f"Failed {eid}: {ex}")
