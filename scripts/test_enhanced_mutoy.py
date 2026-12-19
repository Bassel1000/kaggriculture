import kaggle_environments, importlib.util, copy

spec = importlib.util.spec_from_file_location('boatlee', 'rivals/boatlee/boatlee_v21_decoded.py')
mb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mb)

ag_b = mb.agent
mutoy_mod = mb._MUTOY

# Add impact slot sorting to MUTOY
def agent_enhanced_mutoy(obs, config=None):
    act = mutoy_mod.agent(obs)
    mkt = list(act.get("market", []) or [])
    if len(mkt) > 1:
        # Sort sells first by gross potential value, buys last
        sells = [o for o in mkt if o[0] == "SELL"]
        buys = [o for o in mkt if o[0] != "SELL"]
        # Sort sells by priority: MELON, WOOL, MILK, STRAWBERRY, FERTILIZER, WHEAT
        prio = {"MELON": 10, "WOOL": 8, "MILK": 7, "STRAWBERRY": 6, "FERTILIZER": 4, "WHEAT": 2}
        sells.sort(key=lambda o: -prio.get(o[1], 1) * int(o[2] or 1))
        act["market"] = (sells + buys)[:10]
    return act

env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0, 'townCenterSellInterval': 24, 'townShopSellInterval': 4})
s1 = env.run([agent_enhanced_mutoy, ag_b])
print("Enhanced MUTOY (Seat 0) vs Boatlee (Seat 1):", s1[-1][0].reward, s1[-1][1].reward)

s2 = env.run([ag_b, agent_enhanced_mutoy])
print("Boatlee (Seat 0) vs Enhanced MUTOY (Seat 1):", s2[-1][0].reward, s2[-1][1].reward)
