import os
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

# Download representative replays: worst blowouts, medium losses, close losses
target_eids = [
    105945440, # $36,599 vs $69,256 (worst blowout -32.6k)
    105952656, # $53,601 vs $87,728 (-34.1k)
    106028743, # $51,716 vs $73,644 (-21.9k)
    106017790, # $55,569 vs $70,575 (-15.0k)
    105959314, # $83,513 vs $108,663 (-25.1k)
    105950027, # $74,011 vs $96,058 (-22.0k)
    105917143, # $82,593 vs $105,804 (-23.2k)
    106075404, # $69,415 vs $77,088 (-7.6k)
    106036174, # $93,405 vs $100,606 (-7.2k)
    105912707, # $159,843 (huge win)
]

os.makedirs("rivals/replays/v62", exist_ok=True)

for eid in target_eids:
    target = f"rivals/replays/v62/episode-{eid}-replay.json"
    if not os.path.exists(target):
        print(f"Downloading replay {eid}...")
        try:
            api.competition_episode_replay(eid, path="rivals/replays/v62")
            print(f"Downloaded {eid}")
        except Exception as ex:
            print(f"Failed {eid}: {ex}")
    else:
        print(f"Already exists: {eid}")
