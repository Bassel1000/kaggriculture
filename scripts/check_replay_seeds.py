import json, glob

for p in glob.glob("rivals/replays/v64/episode-*-replay.json"):
    d = json.load(open(p, encoding='utf-8'))
    cfg = d.get("configuration", {})
    eid = p.split("-")[1]
    print(f"Ep {eid}: Seed = {cfg.get('seed')}, townCenter = {cfg.get('townCenterSellInterval')}, townShop = {cfg.get('townShopSellInterval')}")
