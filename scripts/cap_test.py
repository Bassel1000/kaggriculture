import importlib.util, pathlib
import kaggle_environments
ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")
spec=importlib.util.spec_from_file_location("v51", str(ROOT/"build"/"main.py"))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
v51=mod.agent
cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
class Cap:
    def __init__(self, agent):
        self.agent=agent
    def __call__(self, obs, config=None):
        # obs may be dict with day/hour
        try:
            step = obs.get("step", None)
            if step is None:
                step = obs.get("day",0)*24+obs.get("hour",0)
            else:
                step = int(step)
        except Exception as e:
            print(f"obs keys {list(obs.keys()) if isinstance(obs,dict) else type(obs)} err {e}")
            step=0
        if step<5 or step==48:
            try:
                shed=obs.get("private",{}).get("shed",{})
                money=obs.get("farms",[{}])[obs.get("player",0)].get("money")
                price=obs.get("market",{}).get("prices",{}).get("WHEAT")
                print(f"step {step} day {obs.get('day')} hour {obs.get('hour')} shed {shed} money {money} priceW {price}")
            except Exception as e:
                print(f"err2 {e} obs {str(obs)[:500]}")
            act=self.agent(obs, config)
            print(f"  -> market {act.get('market')}")
            return act
        return self.agent(obs, config)
env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
env.run([Cap(v51),"starter"])
print("done")
