import os
import json
import glob
from kaggle.api.kaggle_api_extended import KaggleApi

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()

target_eids = [
    106195206, # -34,329
    106187874, # -25,004
    106185132, # -22,392
    106368516, # -18,739
    106217059, # -18,669
    106175087, # -18,545
    106296456, # -17,999
    106179650, # -17,942
    106388441, # -16,417
    106486666, # -15,567
    106389366, # -15,289
]

os.makedirs("rivals/replays/v63", exist_ok=True)

for eid in target_eids:
    target = f"rivals/replays/v63/episode-{eid}-replay.json"
    if not os.path.exists(target):
        print(f"Downloading replay {eid}...")
        try:
            api.competition_episode_replay(eid, path="rivals/replays/v63")
            print(f"Downloaded {eid}")
        except Exception as ex:
            print(f"Failed {eid}: {ex}")
    else:
        print(f"Already exists: {eid}")

# Now forensic analysis
sub_id = 56057136
with open("rivals/episodes/v63/sub_56057136.json", "r", encoding="utf-8") as f:
    all_eps = json.load(f)

for eid in target_eids:
    path = f"rivals/replays/v63/episode-{eid}-replay.json"
    if not os.path.exists(path):
        continue
    data = json.load(open(path, encoding='utf-8'))
    steps = data.get("steps", [])
    if not steps:
        continue

    v_seat = None
    opp_sub = None
    for e in all_eps:
        ep_obj = e.get("episode") or e
        if str(ep_obj.get("id")) == str(eid):
            for i, a in enumerate(ep_obj.get("agents") or []):
                if a.get("submissionId") == sub_id:
                    v_seat = i
                else:
                    opp_sub = a.get("submissionId")
            break

    if v_seat is None:
        continue
    opp_seat = 1 - v_seat
    v_rew = steps[-1][v_seat].get("reward") or 0
    opp_rew = steps[-1][opp_seat].get("reward") or 0
    diff = v_rew - opp_rew

    print(f"\n=======================================================")
    print(f"Ep {eid}: Seat {v_seat} (v63: ${v_rew:,.0f}) vs Seat {opp_seat} (Opp {opp_sub}: ${opp_rew:,.0f}) | Diff: {diff:+,.0f}")
    print(f"=======================================================")

    print(f"{'Step/Day':<10} | {'v63 Money':<10} | {'Opp Money':<10} | {'v63 Cows':<8} | {'v63 Shp':<7} | {'Opp Cows':<8} | {'Opp Shp':<7} | {'v63 Wd':<6} | {'Opp Wd':<6}")
    print("-" * 92)

    # Track sales totals
    v_sales = {}
    opp_sales = {}

    for s_idx, step_data in enumerate(steps):
        obs = step_data[0].get("observation") or {}
        farms = obs.get("farms") or [{}, {}]

        if s_idx in (24, 72, 120, 240, 360, 480, 600, 696, 719):
            day = s_idx // 24
            m0 = farms[v_seat].get("money", 0)
            m1 = farms[opp_seat].get("money", 0)

            v_tiles = farms[v_seat].get("tiles") or []
            opp_tiles = farms[opp_seat].get("tiles") or []

            v_cows = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
            v_sheep = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
            v_weeds = sum(1 for row in v_tiles for t in (row or []) if isinstance(t, dict) and t.get("crop") == "WEED")

            opp_cows = sum(1 for row in opp_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "COW")
            opp_sheep = sum(1 for row in opp_tiles for t in (row or []) if isinstance(t, dict) and t.get("animal") == "SHEEP")
            opp_weeds = sum(1 for row in opp_tiles for t in (row or []) if isinstance(t, dict) and t.get("crop") == "WEED")

            print(f"D{day:<2} (s{s_idx:<3}) | ${m0:<9,.0f} | ${m1:<9,.0f} | {v_cows:<8} | {v_sheep:<7} | {opp_cows:<8} | {opp_sheep:<7} | {v_weeds:<6} | {opp_weeds:<6}")

        # Check actions for seed/animal purchases
        for p_idx, p_seat in [(0, v_seat), (1, opp_seat)]:
            act = step_data[p_seat].get("action") or {}
            mkt = act.get("market") or []
            for order in mkt:
                if isinstance(order, (list, tuple)) and len(order) >= 2 and order[0] == "SELL":
                    item = order[1]
                    qty = order[2] if len(order) >= 3 else 1
                    target = v_sales if p_idx == 0 else opp_sales
                    target[item] = target.get(item, 0) + qty

    print(f"v63 Sales Totals: {v_sales}")
    print(f"Opp Sales Totals: {opp_sales}")
