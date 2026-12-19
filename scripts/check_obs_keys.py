import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=True)
env.reset()

print("step 0 obs0 keys:", env.state[0].observation.keys())
print("step 0 obs0 player:", env.state[0].observation.get("player"))
print("step 0 obs1 player:", env.state[1].observation.get("player"))
print("step 0 obs0 step:", env.state[0].observation.get("step"))
print("step 0 obs1 step:", env.state[1].observation.get("step"))

env.step([{"farmer": ["PASS"]}, {"farmer": ["PASS"]}])
print("\nstep 1 obs0 step:", env.state[0].observation.get("step"))
print("step 1 obs1 step:", env.state[1].observation.get("step"))
print("step 1 obs0 day/hour:", env.state[0].observation.get("day"), env.state[0].observation.get("hour"))
print("step 1 obs1 day/hour:", env.state[1].observation.get("day"), env.state[1].observation.get("hour"))
