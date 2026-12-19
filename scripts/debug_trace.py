import importlib.util, pathlib, json, copy
import kaggle_environments
ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")
def load(p,name):
    spec=importlib.util.spec_from_file_location(name,str(p))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent
v50=load(ROOT/"build"/"main_v50.py","v50")
v51=load(ROOT/"build"/"main.py","v51")

def trace(agent, name):
    cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
    env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
    env.run([agent,"starter"])
    for step in [0,1,2,24,48,96,240,480,719]:
        if step < len(env.steps):
            obs = env.steps[step]
            p0 = obs[0]
            farm0 = p0.observation.farms[0]
            farm1 = p0.observation.farms[1]
            mkt = p0.observation.market
            priv0 = p0.observation.private
            print(f"{name} step{step} cash {farm0['money']:.0f} opp {farm1['money']:.0f} invW {mkt['inventory']['WHEAT']} pW {mkt['prices']['WHEAT']} invM {mkt['inventory']['MELON']} pM {mkt['prices']['MELON']} shed {priv0['shed']} shops {p0.observation.town['unlocked_shops']}")

trace(v50,"v50")
print("---")
trace(v51,"v51")


