"""Build v51 pure-math: Lugovoy field + exact engine math, no clone transplant.
Field: Lugovoy 8C/4S ROI-optimal; Market: exact price with hinge, drain with
config-aware center/shop intervals, reservation R=base*frac*ramp*min(1,drain/ahead),
impact-sorted sells, wheat feed protection, no clone gate, no _LUG front-run.
"""
import base64, json, os, zlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LUG=os.path.join(ROOT,"rivals/lugovoy_schedule.json")
lug=json.load(open(LUG))
raw=json.dumps(lug, separators=(",",":")).encode()
b85=base64.b85encode(zlib.compress(raw,9)).decode()
print(f"lug {len(raw)}->{len(b85)}")
WRAPPER='''"""v51 Pure Math — Lugovoy field + exact engine equations (no clone)."""
import base64, copy, json, math, zlib
_LUG_B85="@@LUG@@"
_LUG=json.loads(zlib.decompress(base64.b85decode(_LUG_B85)).decode())
HINGE_GAIN=8.0
class SL:
    I0=10000; FLOOR=1
    # exact engine MARKET_PARAMS kaggriculture.py:41 - hinge for CARROT/TOMATO/EGG below
    MP={"WHEAT":{"base":25,"T":400,"below":"sqrt","bt":0.80,"above":"log","at":0.20},"CARROT":{"base":35,"T":450,"below":"hinge","bt":1.00,"above":"sqrt","at":0.70},"TOMATO":{"base":60,"T":200,"below":"hinge","bt":0.40,"above":"sqrt","at":0.60},"STRAWBERRY":{"base":120,"T":100,"below":"sqrt","bt":0.70,"above":"linear","at":1.60},"MELON":{"base":250,"T":300,"below":"log","bt":0.20,"above":"sq","at":3.60},"EGG":{"base":50,"T":332,"below":"hinge","bt":0.40,"above":"log","at":0.20},"MILK":{"base":160,"T":122,"below":"sqrt","bt":0.60,"above":"linear","at":1.60},"WOOL":{"base":200,"T":105,"below":"log","bt":0.20,"above":"sq","at":3.20},"FERTILIZER":{"base":100,"T":200,"below":"linear","bt":0.40,"above":"linear","at":0.40}}
    SHOP={"BAKERY":("EGG","WHEAT"),"PIZZA_SHOP":("MILK","TOMATO","WHEAT"),"BRUNCH_SPOT":("EGG","WHEAT","STRAWBERRY"),"YARN_STORE":("WOOL",),"ICE_CREAM_SHOP":("STRAWBERRY","MILK","WHEAT"),"PET_CAFE":("CARROT",),"SMOOTHIE_SHOP":("STRAWBERRY","MILK"),"FARMERS_MARKET":("WHEAT","CARROT","TOMATO","STRAWBERRY")}
    CENTER=tuple(k for k in MP if k!="FERTILIZER")
    SELLABLE=("STRAWBERRY","MELON","MILK","WOOL","EGG","TOMATO","CARROT","WHEAT","FERTILIZER")
    @classmethod
    def shape(cls,f,x,T=None):
        x=max(0.0,float(x))
        if f=="linear": return x
        if f=="sq": return x*x
        if f=="sqrt": return math.sqrt(x)
        if f=="log": return math.log(1+x)
        if f=="log10": return math.log10(1+x)
        if f=="hinge":
            if not T or T<=0: return x
            u=x/float(T)
            return u + HINGE_GAIN*max(0.0, u-1.0)**2
        return x
    @classmethod
    def price(cls,it,inv):
        if it not in cls.MP: return 1
        p=cls.MP[it]; base=p["base"]; T=p["T"]
        if inv<cls.I0:
            f=p["below"]; amp=p["bt"]*base/max(1e-9, cls.shape(f,T,T))
            v=base+amp*cls.shape(f,cls.I0-inv,T)
        else:
            f=p["above"]; amp=p["at"]*base/max(1e-9, cls.shape(f,T,T))
            v=base-amp*cls.shape(f,inv-cls.I0,T)
        return max(1,int(round(v)))
    @classmethod
    def drain(cls,it,step,shops,shop_interval=4,center_interval=24):
        if it=="FERTILIZER": return 0.0
        unlocked=set(shops or []); live=0; pend=[]
        for n,prods in cls.SHOP.items():
            if it not in prods: continue
            w=2 if len(prods)==1 else 1
            if n in unlocked: live+=w
            else: pend.append(w)
        pend_sum=sum(pend); n_locked=len(cls.SHOP)-len(unlocked); total=0.0
        is_center=it in cls.CENTER
        for s in range(step,720):
            d=s//24
            if s%shop_interval==0:
                total+=live
                if pend_sum and n_locked>0:
                    exp=min(n_locked, max(0, d//3+1-len(unlocked)))
                    total+=pend_sum*(exp/n_locked)
            if is_center and s%center_interval==0:
                if center_interval>=24:
                    total+=1
                else:
                    total+=4 if d>=20 else (2 if d>=10 else 1)
        return total
    @staticmethod
    def parse(obs):
        seat=1 if int(obs.get("player",0)or 0)==1 else 0
        step=int(obs.get("step", obs.get("day",0)*24+obs.get("hour",0)) or 0)
        farms=obs.get("farms",[])or []
        farm=farms[seat] if seat<len(farms) else {}
        opp=farms[1-seat] if 1-seat<len(farms) else {}
        priv=obs.get("private",{})or {}
        market=obs.get("market",{})or {}
        town=obs.get("town",{})or {}
        return {"seat":seat,"step":step,"farm":farm,"opp":opp,"shed":priv.get("shed",{})or {},"seeds":priv.get("seeds",{})or {},"invs":priv.get("inventories",[])or [],"inv":market.get("inventory",{})or {},"prices":market.get("prices",{})or {},"shops":town.get("unlocked_shops",[])or [],"day":int(obs.get("day",step//24)or 0)}

def cnt(farm,kind,name):
    c=0
    for row in farm.get("tiles",[])or []:
        for t in row or []:
            if not isinstance(t,dict): continue
            if kind=="animal":
                a=t.get("animal")
                if a and (name is None or a==name): c+=1
            elif t.get("kind")=="PLANT" and t.get("crop")==name: c+=1
    return c

SUPPLY={"MILK":("animal","COW"),"WOOL":("animal","SHEEP"),"EGG":("animal","GOOSE"),"FERTILIZER":("animal",None),"STRAWBERRY":("crop","STRAWBERRY"),"MELON":("crop","MELON"),"WHEAT":("crop","WHEAT"),"CARROT":("crop","CARROT"),"TOMATO":("crop","TOMATO")}
def osc(s,it):
    d=SUPPLY.get(it)
    if not d: return 1.0
    k,n=d
    mine=cnt(s["farm"],k,n); theirs=cnt(s["opp"],k,n)
    if mine<=0: return 1.0 if theirs>0 else 0.0
    return max(0.0,min(2.0,theirs/float(mine)))

class MarketMath:
    RF={"WHEAT":0.55,"CARROT":0.5,"TOMATO":0.5,"STRAWBERRY":0.45,"MELON":0.4,"EGG":0.5,"MILK":0.45,"WOOL":0.4,"FERTILIZER":0.5}
    RS=576; RE=716; PRESS=82
    @classmethod
    def reserve(cls,it,s,center_interval=24,shop_interval=4):
        base=SL.MP[it]["base"]; frac=cls.RF.get(it,0.5); step=s["step"]
        if step>=cls.RS:
            span=max(1,cls.RE-cls.RS)
            frac*=max(0.0,(cls.RE-step)/span)
        drain=SL.drain(it,step,s["shops"],shop_interval=shop_interval,center_interval=center_interval)
        shed=int(s["shed"].get(it,0)or 0)
        stand=0
        if it in ("MILK","WOOL","EGG"):
            a="COW" if it=="MILK" else ("SHEEP" if it=="WOOL" else "GOOSE")
            stand=cnt(s["farm"],"animal",a)*5
        elif it in ("WHEAT","CARROT","TOMATO","STRAWBERRY","MELON"):
            stand=cnt(s["farm"],"crop",it)*2
        ahead=(shed+stand)*(1+osc(s,it))
        if ahead>0: frac*=min(1.0,drain/max(1,ahead))
        return base*frac
    @classmethod
    def sells(cls,s,slots,short,center_interval=24,shop_interval=4,already=None):
        if slots<=0: return []
        shed=s["shed"]; inv=s["inv"]
        load=sum(max(0,int(v or 0)) for v in shed.values() if isinstance(v,(int,float)))
        forced=load>=cls.PRESS or short>0
        # wheat feed protection
        placed=cnt(s["farm"],"animal",None)
        shed_animals=int(shed.get("COW",0)or 0)+int(shed.get("SHEEP",0)or 0)+int(shed.get("GOOSE",0)or 0)
        total_animals=placed+shed_animals
        wheat_held=int(shed.get("WHEAT",0)or 0)
        wheat_in_inv=sum(int(v.get("WHEAT",0)or 0) for v in s["invs"] if isinstance(v,dict))
        wheat_need=max(0, total_animals*2 - (wheat_held + wheat_in_inv))
        if s["step"]<72: wheat_keep_base=5
        elif s["step"]<240: wheat_keep_base=7
        else: wheat_keep_base=5
        if not forced:
            return []
        already=already or {}
        cands=[]
        for it in SL.SELLABLE:
            held=int(shed.get(it,0)or 0)
            if held<=0: continue
            already_sold=int(already.get(it,0) or 0)
            avail=max(0, held - already_sold)
            if avail<=0: continue
            if it=="WHEAT":
                # never extra wheat beyond schedule - feed protected
                continue
            cur=int(inv.get(it,10000)or 10000)
            if forced:
                n=avail
            else:
                # race gate per item
                drain=SL.drain(it,s["step"],s["shops"],shop_interval=shop_interval,center_interval=center_interval)
                stand=0
                if it in ("MILK","WOOL","EGG"):
                    a="COW" if it=="MILK" else ("SHEEP" if it=="WOOL" else "GOOSE")
                    stand=cnt(s["farm"],"animal",a)*5
                elif it in ("WHEAT","CARROT","TOMATO","STRAWBERRY","MELON"):
                    stand=cnt(s["farm"],"crop",it)*2
                ahead=(held+stand)*(1+osc(s,it))
                if ahead>0 and drain/ahead >= 1.0:
                    continue
                R=cls.reserve(it,s,center_interval=center_interval,shop_interval=shop_interval)
                n=0
                while n<avail and SL.price(it,cur+n)>=R:
                    n+=1
            if n>0:
                impact=n*(SL.price(it,cur) - SL.price(it,cur+n)) if n>0 else 0
                gross=SL.price(it,cur)*n
                cands.append((impact,gross,it,n))
        cands.sort(reverse=True)
        return [["SELL",it,q] for _,_,it,q in cands[:slots]]

def need_cash(orders,prices):
    seeds={"WHEAT":10,"CARROT":20,"TOMATO":50,"STRAWBERRY":100,"MELON":80}
    animals={"GOOSE":300,"COW":400,"SHEEP":500}
    tot=0
    for o in orders:
        if not isinstance(o,list) or not o: continue
        if o[0]=="BUY_SEED" and len(o)>=3: tot+=seeds.get(o[1],0)*int(o[2]or 0)
        elif o[0]=="BUY_ANIMAL" and len(o)>=3: tot+=animals.get(o[1],0)*int(o[2]or 0)
        elif o[0]=="BUY_PRODUCT" and len(o)>=3: tot+=int(prices.get(o[1],50)or 50)*int(o[2]or 0)
        elif o[0]=="BUY_LAND": tot+=4000
    return tot

def get_step(obs):
    raw=obs.get("step",None)
    if raw is not None: return int(raw or 0), False
    return int(obs.get("day",0)*24+obs.get("hour",0)), True
def get_config_intervals(config):
    shop=4; center=24
    if config is not None:
        try:
            if isinstance(config, dict):
                if "townShopSellInterval" in config: shop=int(config["townShopSellInterval"])
                if "townCenterSellInterval" in config: center=int(config["townCenterSellInterval"])
            else:
                if hasattr(config,"townShopSellInterval"): shop=int(getattr(config,"townShopSellInterval"))
                if hasattr(config,"townCenterSellInterval"): center=int(getattr(config,"townCenterSellInterval"))
                # fallback dict-like get
                try:
                    v=config.get("townShopSellInterval", None)
                    if v is not None: shop=int(v)
                except: pass
                try:
                    v=config.get("townCenterSellInterval", None)
                    if v is not None: center=int(v)
                except: pass
        except: pass
    return shop, center
def align(base,n):
    hands=list(base.get("hands")or [])
    if len(hands)<n: hands+= [["PASS"]]*(n-len(hands))
    base["hands"]=hands[:n]
    return base
_weed_pending={}; _wl_step=-1; _wl_day=-1
def weed_repair(obs,action,step,seat):
    global _weed_pending,_wl_step,_wl_day
    day=int(obs.get("day",step//24)or 0)
    if step==0 or step<=_wl_step or day!=_wl_day:
        _weed_pending={}
    _wl_step=step; _wl_day=day
    farm=(obs.get("farms",[])or [{}])[seat]
    tiles=farm.get("tiles",[])or []
    pos=[farm.get("farmer",[0,0]), *list(farm.get("hands",[])or [])]
    ops=[action.get("farmer")or ["PASS"], *(action.get("hands")or [])]
    orig=len(ops)
    ops.extend([["PASS"]]*max(0,len(pos)-len(ops)))
    for ai,p in enumerate(pos):
        sched=ops[ai] if isinstance(ops[ai],list) and ops[ai] else ["PASS"]
        pend=_weed_pending.get(ai)
        if pend:
            ops[ai]=pend.pop(0)
            if sched[0]!="PASS": pend.append(sched)
            if pend: _weed_pending[ai]=pend
            else: _weed_pending.pop(ai,None)
            continue
        if sched[0] in {"BUILD_PASTURE","BUILD_COOP","PLANT","PLACE"}:
            try:
                x,y=int(p[0]),int(p[1])
                tile=tiles[y][x]
                is_weed=isinstance(tile,dict) and tile.get("kind")=="WEED"
            except: is_weed=False
            if is_weed:
                ops[ai]=["DIG"]
                _weed_pending[ai]=[sched]
    keep=max(orig,len(pos))
    action["farmer"]=ops[0]; action["hands"]=ops[1:keep]
    return action

def agent(obs, config=None):
    try:
        step,server=get_step(obs)
        seat=1 if int(obs.get("player",0)or 0)==1 else 0
        shop_interval,center_interval=get_config_intervals(config)
        s=SL.parse(obs)
        idx=min(step+1 if server else step, len(_LUG)-1)
        base=copy.deepcopy(_LUG[idx] or {})
        if server and step==0:
            opening=_LUG[0] or {}
            merged=[list(o) for o in (opening.get("market")or [])]
            for o in (base.get("market")or []):
                if len(merged)>=10: break
                merged.append(list(o))
            base["market"]=merged[:10]
        farm=s["farm"]; n=len(farm.get("hands",[])or [])
        base=align(base,n)
        base=weed_repair(obs,base,step,seat)
        base=align(base,n)
        # wheat guard + sells-first when pressured
        shed=s["shed"]; tot=sum(max(0,int(v or 0)) for v in shed.values() if isinstance(v,(int,float)))
        if tot>=MarketMath.PRESS:
            mkt=[o for o in (base.get("market")or []) if isinstance(o,list) and o]
            buys=[o for o in mkt if o[0] in ("BUY_PRODUCT","BUY_SEED")]
            if buys:
                sells=[o for o in mkt if o[0]=="SELL"]
                if sells:
                    others=[o for o in mkt if o[0]!="SELL" and o not in buys]
                    sells.sort(key=lambda o: -int(o[2]) if len(o)>=3 else 0)
                    base["market"]=(sells+others+buys)[:10]
        # pure-math market: keep schedule SELLs (proven) + add reservation extra only when race/forced
        sched_mkt=list(base.get("market")or [])
        # keep all schedule orders; extra will be additional sells beyond schedule
        already={}
        for o in sched_mkt:
            if isinstance(o,list) and len(o)>=3 and o[0]=="SELL":
                already[o[1]]=already.get(o[1],0)+int(o[2] or 0)
        # short based on buys in schedule
        buys_in_sched=[o for o in sched_mkt if isinstance(o,list) and o and o[0] in ("BUY_SEED","BUY_ANIMAL","BUY_LAND","BUY_PRODUCT")]
        short=max(0, need_cash(buys_in_sched, s["prices"])-float(farm.get("money",0)or 0))
        extra=MarketMath.sells(s, 10-len(sched_mkt), short, center_interval=center_interval, shop_interval=shop_interval, already=already)
        # merge: keep schedule order, append extra sorted by impact
        base["market"]=(sched_mkt+extra)[:10]
        # if extra has high impact, optionally sort SELLs by impact within market
        # keep buys/hires order, but sort SELLs inside market by impact
        sells_in_market=[o for o in base["market"] if isinstance(o,list) and o and o[0]=="SELL"]
        if len(sells_in_market)>1:
            # sort sells by impact
            def impact_of(o):
                it=o[1]; qty=int(o[2] or 0)
                cur=int(s["inv"].get(it,10000) or 10000)
                return qty*(SL.price(it,cur)-SL.price(it,cur+qty))
            sells_in_market.sort(key=lambda o: -impact_of(o))
            # rebuild market with sorted sells first, then non-sells in original order
            non_sells=[o for o in base["market"] if not (isinstance(o,list) and o and o[0]=="SELL")]
            base["market"]=(sells_in_market+non_sells)[:10]
        return {"farmer":list(base.get("farmer")or ["PASS"]),"hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])],"market":[list(o) for o in (base.get("market")or [])][:10]}
    except Exception:
        try:
            seat=1 if int(obs.get("player",0)or 0)==1 else 0
            farm=(obs.get("farms",[])or [{}])[seat]
            n=len(farm.get("hands",[])or [])
            return {"farmer":["PASS"],"hands":[["PASS"]]*n,"market":[]}
        except: return {"farmer":["PASS"],"hands":[],"market":[]}
def kaggle_submission_agent(obs,config=None):
    return agent(obs,config)
'''
out=WRAPPER.replace("@@LUG@@",b85)
open(os.path.join(ROOT,"build","main.py"),"w",encoding="utf-8").write(out)
open(os.path.join(ROOT,"build","main_v51.py"),"w",encoding="utf-8").write(out)
compile(out, os.path.join(ROOT,"build","main.py"), "exec")
print(f"wrote v51 {len(out)} chars")
