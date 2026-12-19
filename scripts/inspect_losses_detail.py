import json

eids = [105945440, 105952656, 105959314, 105912707, 106028743]
for eid in eids:
    path = f"rivals/replays/v62/episode-{eid}-replay.json"
    d = json.load(open(path, encoding='utf-8'))
    steps = d['steps']
    r0, r1 = steps[-1][0]['reward'], steps[-1][1]['reward']
    print(f"\n==========================================")
    print(f"=== Ep {eid}: p0=${r0:,.0f} vs p1=${r1:,.0f} ===")
    print(f"==========================================")
    for s in (24, 120, 240, 360, 480, 600, 696, 719):
        f0 = steps[s][0]['observation']['farms'][0]
        f1 = steps[s][0]['observation']['farms'][1]
        m0 = f0.get('money', 0)
        m1 = f1.get('money', 0)
        c0 = sum(1 for row in f0.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('animal')=='COW')
        c1 = sum(1 for row in f1.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('animal')=='COW')
        sh0 = sum(1 for row in f0.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('animal')=='SHEEP')
        sh1 = sum(1 for row in f1.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('animal')=='SHEEP')
        w0 = sum(1 for row in f0.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('crop')=='WEED')
        w1 = sum(1 for row in f1.get('tiles',[]) for t in row if isinstance(t,dict) and t.get('crop')=='WEED')
        print(f"s{s:3d} (d{s//24:2d}): p0 ${m0:8,.0f} (c:{c0} s:{sh0} w:{w0}) | p1 ${m1:8,.0f} (c:{c1} s:{sh1} w:{w1})")

    # Check market prices at end of game vs mid game
    print("\nPrices at s120, s360, s600, s718:")
    for s in (120, 360, 600, 718):
        mkt = steps[s][0]['observation'].get('market', {}).get('prices', {})
        print(f"s{s:3d}: MILK={mkt.get('MILK')}, WOOL={mkt.get('WOOL')}, MELON={mkt.get('MELON')}, STRAW={mkt.get('STRAWBERRY')}, FERT={mkt.get('FERTILIZER')}, WHEAT={mkt.get('WHEAT')}")

    # Check shed contents of both players before terminal liquidation
    shed0 = steps[715][0]['observation']['farms'][0].get('shed', {})
    shed1 = steps[715][0]['observation']['farms'][1].get('shed', {})
    print(f"\nShed at s715:")
    print(f"p0: {shed0}")
    print(f"p1: {shed1}")

    # Check town demand
    town = steps[715][0]['observation'].get('town', {})
    print(f"Town center/shop intervals: center={town.get('townCenterSellInterval', 24)}, shop={town.get('townShopSellInterval', 4)}")
