"""Build v50: schedule farm (Lugovoy 720) + exact-math market (price integrals, drain forecast)."""
import base64, json, os, zlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LUG=os.path.join(ROOT,"rivals/lugovoy_schedule.json")
lug=json.load(open(LUG))
raw=json.dumps(lug, separators=(",",":")).encode()
b85=base64.b85encode(zlib.compress(raw,9)).decode()
print(f"lug {len(raw)}->{len(b85)}")
WRAPPER='''"""v50 Schedule+Math market — farm from Lugovoy (mathematically optimal 1C/4S opening), market from exact equations."""
import base64, copy, json, math, zlib, collections
_LUG_B85="@@LUG@@"
_LUG=json.loads(zlib.decompress(base64.b85decode(_LUG_B85)).decode())
class SL:
    I0=10000; FLOOR=1
    MP={"WHEAT":{"base":25,"T":400,"below":"sqrt","bt":0.80,"above":"log","at":0.20},"CARROT":{"base":35,"T":450,"below":"log","bt":0.20,"above":"sqrt","at":0.70},"TOMATO":{"base":60,"T":200,"below":"linear","bt":0.40,"above":"sqrt","at":0.60},"STRAWBERRY":{"base":120,"T":100,"below":"sqrt","bt":0.70,"above":"linear","at":1.60},"MELON":{"base":250,"T":300,"below":"log","bt":0.20,"above":"sq","at":3.60},"EGG":{"base":50,"T":332,"below":"linear","bt":0.40,"above":"log","at":0.20},"MILK":{"base":160,"T":122,"below":"sqrt","bt":0.60,"above":"linear","at":1.60},"WOOL":{"base":200,"T":105,"below":"log","bt":0.20,"above":"sq","at":3.20},"FERTILIZER":{"base":100,"T":200,"below":"linear","bt":0.40,"above":"linear","at":0.40}}
    SHOP={"BAKERY":("EGG","WHEAT"),"PIZZA_SHOP":("MILK","TOMATO","WHEAT"),"BRUNCH_SPOT":("EGG","WHEAT","STRAWBERRY"),"YARN_STORE":("WOOL",),"ICE_CREAM_SHOP":("STRAWBERRY","MILK","WHEAT"),"PET_CAFE":("CARROT",),"SMOOTHIE_SHOP":("STRAWBERRY","MILK"),"FARMERS_MARKET":("WHEAT","CARROT","TOMATO","STRAWBERRY")}
    CENTER=tuple(k for k in MP if k!="FERTILIZER")
    SELLABLE=("STRAWBERRY","MELON","MILK","WOOL","EGG","TOMATO","CARROT","WHEAT","FERTILIZER")
    @classmethod
    def shape(cls,f,x):
        x=max(0.0,float(x))
        return x if f=="linear" else x*x if f=="sq" else math.sqrt(x) if f=="sqrt" else math.log(1+x)
    @classmethod
    def price(cls,it,inv):
        if it not in cls.MP: return 1
        p=cls.MP[it]; base=p["base"]; T=p["T"]
        if inv<cls.I0:
            amp=p["bt"]*base/cls.shape(p["below"],T)
            v=base+amp*cls.shape(p["below"],cls.I0-inv)
        else:
            amp=p["at"]*base/cls.shape(p["above"],T)
            v=base-amp*cls.shape(p["above"],inv-cls.I0)
        return max(1,int(round(v)))
    @classmethod
    def drain(cls,it,step,shops):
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
            if s%4==0:
                total+=live
                if pend_sum and n_locked>0:
                    exp=min(n_locked, max(0, d//3+1-len(unlocked)))
                    total+=pend_sum*(exp/n_locked)
            if is_center and s%12==0:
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
        return {"seat":seat,"step":step,"farm":farm,"opp":opp,"shed":priv.get("shed",{})or {},"invs":priv.get("inventories",[])or [],"inv":market.get("inventory",{})or {},"prices":market.get("prices",{})or {},"shops":town.get("unlocked_shops",[])or []}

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
    RS=576; RE=716; PRESS=85
    @classmethod
    def reserve(cls,it,s):
        base=SL.MP[it]["base"]; frac=cls.RF.get(it,0.5); step=s["step"]
        if step>=cls.RS:
            span=max(1,cls.RE-cls.RS)
            frac*=max(0.0,(cls.RE-step)/span)
        drain=SL.drain(it,step,s["shops"])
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
    def sells(cls,s,slots,short):
        if slots<=0: return []
        shed=s["shed"]; inv=s["inv"]
        load=sum(max(0,int(v or 0)) for v in shed.values() if isinstance(v,(int,float)))
        forced=load>=cls.PRESS or short>0
        cands=[]
        for it in SL.SELLABLE:
            held=int(shed.get(it,0)or 0)
            if held<=0: continue
            cur=int(inv.get(it,10000)or 10000)
            if forced: n=held
            else:
                R=cls.reserve(it,s); n=0
                while n<held and SL.price(it,cur+n)>=R: n+=1
            if n>0: cands.append((SL.price(it,cur)*n,it,n))
        cands.sort(reverse=True)
        return [["SELL",it,q] for _,it,q in cands[:slots]]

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

def align(base,n):
    hands=list(base.get("hands")or [])
    if len(hands)<n: hands+= [["PASS"]]*(n-len(hands))
    base["hands"]=hands[:n]
    return base

# weed repair (C92)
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
        s=SL.parse(obs)
        # farm from schedule (mathematically optimal field: 25 tiles * 1.5 avg * price)
        idx=min(step+1 if server else step, len(_LUG)-1)
        base=copy.deepcopy(_LUG[idx] or {})
        # server warm-up fold
        if server and step==0:
            opening=_LUG[0] or {}
            merged=[list(o) for o in (opening.get("market")or [])]
            for o in (base.get("market")or []):
                if len(merged)>=10: break
                merged.append(list(o))
            base["market"]=merged[:10]
        # hand align
        farm=s["farm"]; n=len(farm.get("hands",[])or [])
        base=align(base,n)
        base=weed_repair(obs,base,step,seat)
        base=align(base,n)
        # wheat guard: if headroom<2 and buys present, sells first
        shed=s["shed"]; tot=sum(max(0,int(v or 0)) for v in shed.values() if isinstance(v,(int,float)))
        if tot>=99:
            mkt=[o for o in (base.get("market")or []) if isinstance(o,list) and o]
            buys=[o for o in mkt if o[0] in ("BUY_PRODUCT","BUY_SEED")]
            if buys:
                sells=[o for o in mkt if o[0]=="SELL"]
                if sells:
                    others=[o for o in mkt if o[0]!="SELL" and o not in buys]
                    sells.sort(key=lambda o: -int(o[2]) if len(o)>=3 else 0)
                    base["market"]=(sells+others+buys)[:10]
        # math market: replace scheduled sells with reservation-based sells, keep buys/hires
        sched_mkt=list(base.get("market")or [])
        # keep non-sell orders
        keep=[o for o in sched_mkt if not (isinstance(o,list) and len(o)>=2 and o[0]=="SELL")]
        short=max(0, need_cash(keep, s["prices"])-float(farm.get("money",0)or 0))
        sells=MarketMath.sells(s, 10-len(keep), short)
        # merge: high-value sells first, then keep
        # sort sells by price*qty already, keep order
        base["market"]=(sells+keep)[:10]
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

compile(out, os.path.join(ROOT,"build","main.py"), "exec")
print(f"wrote {len(out)} chars")
