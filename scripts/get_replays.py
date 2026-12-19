"""Download Kaggriculture episode replays for forensic analysis.

Usage:
  python scripts/get_replays.py 114825517 114829868 [...]
  python scripts/get_replays.py --out rivals/replays_v86 114825517 ...
"""
import os
import sys

token_path = os.path.expanduser("~/.kaggle/access_token")
token = (open(token_path).read().strip() if os.path.exists(token_path)
         else os.environ.get("KAGGLE_API_TOKEN", ""))
if token:
    os.environ["KAGGLE_API_TOKEN"] = token

from kaggle.api.kaggle_api_extended import KaggleApi  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
out = "rivals/replays_tmp"
for i, a in enumerate(sys.argv):
    if a == "--out":
        out = sys.argv[i + 1]
        args = [x for x in args if x != out]

os.makedirs(out, exist_ok=True)
api = KaggleApi()
api.authenticate()

for eid in args:
    try:
        api.competition_episode_replay(int(eid), path=out)
        print(f"OK  {eid} -> {out}")
    except Exception as exc:  # noqa: BLE001
        print(f"ERR {eid}: {type(exc).__name__}: {exc}")
