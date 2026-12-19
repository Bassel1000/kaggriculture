import importlib.util, pathlib
import kaggle_environments
ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")
spec=importlib.util.spec_from_file_location("v51", str(ROOT/"build"/"main.py"))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
v51=mod.agent
cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
def make_cap(agent):
    call_count=[0]
    def func(obs, config=None):
        call_count[0]+=1
        if call_count[0]<3:
            print(f"call {call_count[0]} obs keys {list(obs.keys()) if isinstance(obs,dict) else type(obs)} day {obs.get('day') if isinstance(obs,dict) else 'NA'} hour {obs.get('hour') if isinstance(obs,dict) else 'NA'} step {obs.get('step') if isinstance(obs,dict) else 'NA'}")
        try:
            step = obs.get("step", None)
            if step is None:
                step = obs.get("day",0)*24+obs.get("hour",0)
            else:
                step=int(step)
        except:
            step=0
        if step<5 or step==48:
            try:
                shed=obs.get("private",{}).get("shed",{})
                money=obs.get("farms",[{}])[obs.get("player",0)].get("money")
                price=obs.get("market",{}).get("prices",{}).get("WHEAT")
                print(f"step {step} day {obs.get('day')} hour {obs.get('hour')} shed {shed} money {money} priceW {price}")
            except Exception as e:
                print(f"err {e} obs {str(obs)[:400]}")
            act=agent(obs, config)
            print(f"  -> market {act.get('market')}")
            return act
        return agent(obs, config)
    return func
cap=make_cap(v51)
env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
env.run([cap,"starter"])
print("done")
