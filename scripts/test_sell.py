import importlib.util, pathlib, json, copy
import kaggle_environments
ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")
spec=importlib.util.spec_from_file_location("v51", str(ROOT/"build"/"main.py"))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
v51=mod.agent

# Create a mock obs for step1 with known state
# We can run env to step1 and intercept
cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
# Run step0 manually via v51
obs0 = env.state[0].observation
# Actually we need to get observation after step0 has been processed by env initializer
# Use env.run with a single step? Simpler: run env for 1 step with v51 vs starter and capture action at step1
class Capturer:
    def __init__(self, agent):
        self.agent=agent
        self.last_action=None
        self.step=0
    def __call__(self, obs, config=None):
        # obs has step
        act=self.agent(obs, config)
        if obs.get("step",0)==1:
            print(f"CAPTURE step1 obs shed {obs.get('private',{}).get('shed')} inv {obs.get('market',{}).get('inventory',{}).get('WHEAT')} price {obs.get('market',{}).get('prices',{}).get('WHEAT')} money {obs.get('farms',[{}])[obs.get('player',0)]['money']}")
            print(f" action market {act.get('market')}")
            self.last_action=act
        self.step+=1
        return act

cap=Capturer(v51)
env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
env.run([cap,"starter"])
print("final", env.steps[-1][0].reward)
