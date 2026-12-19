"""Competition-close benchmark: seat-debiased, shop RNG, both intervals, pool sampling.
No clone transplant - pure math verification. Closer to Kaggle than vs starter only."""
import importlib.util, pathlib, json, copy, statistics, random
import kaggle_environments

ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path,name):
    spec=importlib.util.spec_from_file_location(name,str(path))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

v51=load_agent(ROOT/"build"/"main.py","v51")
v50=load_agent(ROOT/"build"/"main_v50.py","v50")
# pure lug schedule agent (field only) for baseline
import json as _json, copy as _copy
lug=_json.load(open(ROOT/"rivals"/"lugovoy_schedule.json"))
def make_lug():
    def ag(obs,config=None):
        try:
            step=int(obs.get("step",0) or 0)
            raw=obs.get("step",None)
            server=raw is not None
            idx=min(step+1 if server else step, len(lug)-1)
            base=_copy.deepcopy(lug[idx] or {})
            farm=(obs.get("farms",[])or [{}])[int(obs.get("player",0) or 0)]
            n=len(farm.get("hands",[])or [])
            hands=list(base.get("hands")or [])
            if len(hands)<n: hands+=[["PASS"]]*(n-len(hands))
            base["hands"]=hands[:n]
            return {"farmer":list(base.get("farmer")or ["PASS"]),"hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])],"market":[list(o) for o in (base.get("market")or [])][:10]}
        except: return {"farmer":["PASS"],"hands":[],"market":[]}
    return ag
lug_agent=make_lug()

def duel(a,b,a_name,b_name,seeds=4,center=24,shop=4):
    rows=[]; wins=[0,0]; ties=0; margins=[]
    for seed in range(seeds):
        for swap in [False,True]:
            cfg={"episodeSteps":720,"seed":seed,"townCenterSellInterval":center,"townShopSellInterval":shop}
            env=kaggle_environments.make("kaggriculture",configuration=cfg,debug=False)
            if swap:
                env.run([b,a])
                ra=env.steps[-1][1].reward; rb=env.steps[-1][0].reward
            else:
                env.run([a,b])
                ra=env.steps[-1][0].reward; rb=env.steps[-1][1].reward
            if ra>rb: wins[0]+=1
            elif rb>ra: wins[1]+=1
            else: ties+=1
            margins.append(ra-rb)
            rows.append((seed,swap,ra,rb))
    n=len(rows)
    avg_a=sum(r[2] for r in rows)/n if n else 0
    avg_b=sum(r[3] for r in rows)/n if n else 0
    avg_m=sum(margins)/n if n else 0
    std=statistics.pstdev(margins) if len(margins)>1 else 0
    p=(wins[0]+0.5*ties)/n if n else 0.5
    p=max(0.01,min(0.99,p))
    import math
    elo=400*math.log10(p/(1-p))
    return {"rows":rows,"wins":wins,"ties":ties,"avg_a":avg_a,"avg_b":avg_b,"avg_m":avg_m,"std":std,"p":p,"elo":elo}

def print_block(title,res,a_name,b_name):
    print(f"=== {title} ===")
    for seed,swap,ra,rb in res["rows"]:
        print(f" seed{seed} swap{swap} {a_name} {ra:,.0f} vs {b_name} {rb:,.0f} diff {ra-rb:+,.0f}")
    print(f" -> {a_name} {res['wins'][0]}-{res['wins'][1]}-{res['ties']} avg {res['avg_a']:,.0f} vs {res['avg_b']:,.0f} margin {res['avg_m']:+,.0f} +/-{res['std']:,.0f} p {res['p']:.2f} elo {res['elo']:+.0f}")
    print()

print("v51 competition-close suite - 4 seeds x2 seats =8 games per block, both intervals")
print("engine", kaggle_environments.__version__ if hasattr(kaggle_environments,"__version__") else "unknown")
print()

# Weak pool (starter) - must preserve 150k+ like v50
for ci in [24,12]:
    res=duel(v51,"starter","v51","starter",seeds=3,center=ci)
    print_block(f"v51 vs starter center{ci} (weak pool, must preserve)",res,"v51","starter")
    # also compare v50 as reference
    res2=duel(v50,"starter","v50","starter",seeds=3,center=ci)
    print_block(f"v50 vs starter center{ci} (reference)",res2,"v50","starter")

# Mirror tie bank - should be ~50% wins each, few ties due to schedule deterministic
for ci in [24]:
    res=duel(v51,v51,"v51","v51",seeds=3,center=ci)
    print_block(f"v51 vs v51 mirror center{ci} (tie bank)",res,"v51","v51")

# Head-to-head vs Lugovoy pure (field only) - isolates market edge
for ci in [24]:
    res=duel(v51,lug_agent,"v51","lug",seeds=3,center=ci)
    print_block(f"v51 vs lug pure center{ci} (market edge)",res,"v51","lug")
    res2=duel(v50,lug_agent,"v50","lug",seeds=3,center=ci)
    print_block(f"v50 vs lug pure center{ci}",res2,"v50","lug")

# Head-to-head vs v50 (clone band) - direct improvement
for ci in [24,12]:
    res=duel(v51,v50,"v51","v50",seeds=4,center=ci)
    print_block(f"v51 vs v50 center{ci} (clone band)",res,"v51","v50")

# Shop RNG variance: 8 seeds single opponent
res=duel(v51,"starter","v51","starter",seeds=8,center=24)
print_block("v51 vs starter 8 seeds center24 (YARN_STORE variance)",res,"v51","starter")
print("Guide: |avg_m| <5k = noise per docs/SPEC_TOPMETA.md:245 seat bias; std shows shop RNG; elo vs 50% = rating delta")
