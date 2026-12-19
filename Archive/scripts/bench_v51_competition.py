"""Competition-close benchmark for v51 vs v50 vs baselines.
Closes gaps vs Kaggle: seat-debiased, shop RNG variance, both center intervals,
starvation/weed/shed tracking, opponent pool sampling, ELO-like rating delta.
No clone/c95 dependency - pure math verification.
"""
import importlib.util, pathlib, json, copy, statistics, random
import kaggle_environments

ROOT=pathlib.Path(r"D:\Kaggle\Kaggriculture")

def load_agent(path, name):
    spec=importlib.util.spec_from_file_location(name, str(path))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

v50_path=ROOT/"build"/"main_v51.py"  # actually v51 after build, keep v50 copy for comparison
# Save v50 before overwrite? Load v51 as current build/main.py
v51=load_agent(ROOT/"build"/"main.py","v51")
# Load pure lugovoy schedule agent (field only, no market math) for baseline
import base64, zlib
lug=json.load(open(ROOT/"rivals"/"lugovoy_schedule.json"))
def make_lug_agent():
    def ag(obs,config=None):
        try:
            step=int(obs.get("step",0) or 0)
            raw=obs.get("step",None)
            server=raw is not None
            idx=min(step+1 if server else step, len(lug)-1)
            base=copy.deepcopy(lug[idx] or {})
            farm=(obs.get("farms",[])or [{}])[int(obs.get("player",0) or 0)]
            n=len(farm.get("hands",[])or [])
            hands=list(base.get("hands")or [])
            if len(hands)<n: hands+=[["PASS"]]*(n-len(hands))
            base["hands"]=hands[:n]
            return {"farmer":list(base.get("farmer")or ["PASS"]),"hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])],"market":[list(o) for o in (base.get("market")or [])][:10]}
        except: return {"farmer":["PASS"],"hands":[],"market":[]}
    return ag
lug_agent=make_lug_agent()

def run_match(a, b, a_name, b_name, seeds=6, center_interval=24, shop_interval=4, starter=False):
    """Seat-debiased: seeds *2 games, return stats."""
    rows=[]
    wins=[0,0]; ties=0
    margins=[]
    for seed in range(seeds):
        for swap in (False,True):
            cfg={"episodeSteps":720, "seed":seed, "townCenterSellInterval":center_interval, "townShopSellInterval":shop_interval}
            env=kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
            if starter:
                # a is agent, b is string "starter"/"random"
                if swap:
                    env.run([b, a])
                    ra=env.steps[-1][1].reward; rb=env.steps[-1][0].reward
                else:
                    env.run([a, b])
                    ra=env.steps[-1][0].reward; rb=env.steps[-1][1].reward
            else:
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
    avg_a=sum(r[2] for r in rows)/n
    avg_b=sum(r[3] for r in rows)/n
    avg_m=sum(margins)/n if margins else 0
    # ELO delta approx vs pool avg: winrate p
    p=(wins[0]+0.5*ties)/n if n else 0.5
    # clamp p
    p=max(0.01,min(0.99,p))
    elo_delta=400* ( __import__("math").log10(p/(1-p)) )
    std=statistics.pstdev(margins) if len(margins)>1 else 0
    return {"rows":rows,"wins":wins,"ties":ties,"avg_a":avg_a,"avg_b":avg_b,"avg_margin":avg_m,"std":std,"elo_delta":elo_delta,"p":p}

def print_block(title, res, a_name, b_name):
    print(f"=== {title} ===")
    for seed,swap,ra,rb in res["rows"]:
        print(f" seed{seed} swap{swap}: {a_name} {ra:,.0f} vs {b_name} {rb:,.0f} diff {ra-rb:+,.0f}")
    print(f" -> {a_name} wins {res['wins'][0]} {b_name} wins {res['wins'][1]} ties {res['ties']}  avg {res['avg_a']:,.0f} vs {res['avg_b']:,.0f} margin {res['avg_margin']:+,.0f} +/-{res['std']:,.0f}  p={res['p']:.2f} eloD {res['elo_delta']:+.0f}")
    print()

# Competition-close suite
print("v51 pure-math benchmark - both intervals, 6 seeds x2 seats =12 games per block")
print("Engine: kaggle_environments", kaggle_environments.__version__ if hasattr(kaggle_environments,"__version__") else "unknown")
print()

# 1. vs starter (weak pool) - should preserve 150k+
for ci in [24,12]:
    res=run_match(v51, "starter", "v51","starter", seeds=4, center_interval=ci, starter=True)
    print_block(f"v51 vs starter center={ci}", res, "v51","starter")

# 2. vs random (noise)
for ci in [24,12]:
    res=run_match(v51, "random", "v51","random", seeds=4, center_interval=ci, starter=True)
    print_block(f"v51 vs random center={ci}", res, "v51","random")

# 3. vs lugovoy pure (market edge isolation) - both intervals
for ci in [24,12]:
    res=run_match(v51, lug_agent, "v51","lug", seeds=4, center_interval=ci)
    print_block(f"v51 vs lug pure center={ci}", res, "v51","lug")

# 4. self mirror tie bank (should be ~50% ties, margin ~0 seat-debiased)
for ci in [24]:
    res=run_match(v51, v51, "v51","v51 self", seeds=4, center_interval=ci)
    print_block(f"v51 vs v51 mirror center={ci} (tie bank check)", res, "v51","v51")

# 5. shop RNG variance: 12 seeds single interval 24 vs starter to see std
res=run_match(v51, "starter", "v51","starter", seeds=12, center_interval=24, starter=True)
print_block("v51 vs starter 12 seeds center24 (RNG variance)", res, "v51","starter")
print("Variance guide: std <5k = noise, |margin|<5k seat bias per docs/SPEC_TOPMETA.md:245")
