import importlib.util, pathlib, json
import kaggle_environments
ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")
spec=importlib.util.spec_from_file_location("v51", str(ROOT/"build"/"main.py"))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
v51=mod.agent
spec2=importlib.util.spec_from_file_location("v50", str(ROOT/"build"/"main_v50.py"))
mod2=importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(mod2)
v50=mod2.agent

def make_logger(agent, name):
    def func(obs, config=None):
        step=obs.get("step", obs.get("day",0)*24+obs.get("hour",0))
        act=agent(obs, config)
        if step in [0,1,2,24,48,72,96,120,168,240]:
            # log to file
            with open(f"C:/Users/basse/AppData/Local/Temp/opencode/{name}_market.log","a") as f:
                f.write(f"step {step} market {act.get('market')} shed {obs.get('private',{}).get('shed')} money {obs.get('farms',[{}])[obs.get('player',0)].get('money')}\n")
        return act
    return func

import os
for p in [r"C:/Users/basse/AppData/Local/Temp/opencode/v51_market.log", r"C:/Users/basse/AppData/Local/Temp/opencode/v50_market.log"]:
    try: os.remove(p)
    except: pass

cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
env.run([make_logger(v51,"v51"), make_logger(v50,"v50")])
print("done")
# also run v50 vs starter and v51 vs starter separately to compare
for p in [r"C:/Users/basse/AppData/Local/Temp/opencode/v51_market.log", r"C:/Users/basse/AppData/Local/Temp/opencode/v50_market.log"]:
    print(f"--- {p} ---")
    try:
        print(open(p).read())
    except Exception as e:
        print(e)
