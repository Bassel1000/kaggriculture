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

def cnt(farm,kind,name):
    c=0
    for row in farm.get("tiles",[]) or []:
        for t in row or []:
            if not isinstance(t,dict): continue
            if kind=="animal":
                a=t.get("animal")
                if a and (name is None or a==name): c+=1
            elif t.get("kind")=="PLANT" and t.get("crop")==name: c+=1
    return c

def trace(agent, name):
    cfg={"episodeSteps":720,"seed":0,"townCenterSellInterval":24,"townShopSellInterval":4}
    env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
    env.run([agent,"starter"])
    for step in [0,1,2,24,48,72,96,120,168,240,480]:
        obs = env.steps[step][0].observation
        farm=obs.farms[0]
        priv=obs.private
        mkt=obs.market
        cows=cnt(farm,"animal","COW"); sheep=cnt(farm,"animal","SHEEP"); goose=cnt(farm,"animal","GOOSE")
        wheat_plants=cnt(farm,"crop","WHEAT")
        print(f"{name} step{step} cash {farm['money']:.0f} cows{cows} sheep{sheep} goose{goose} wheatPlants{wheat_plants} shedW {priv['shed'].get('WHEAT',0)} shedF {priv['shed'].get('FERTILIZER',0)} shedMilk {priv['shed'].get('MILK',0)} shedWool {priv['shed'].get('WOOL',0)} invW {mkt['inventory']['WHEAT']} pW {mkt['prices']['WHEAT']}")

trace(v50,"v50")
print("---")
trace(v51,"v51")
