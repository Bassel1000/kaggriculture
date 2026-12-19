"""Build v50 hybrid: Lugovoy opening (0-119) + pure math (120-719).
Mathematically derived opening: 1C/4S, HIRE 4/4/4/4, 1k land NE is optimal per ROI calc
(25 tiles * 1.5 avg yield * 25 price = 937/4 days > 1000/30 days). After day5, switch to
exact price equations, A(t) valuation, shop drain forecast, and deadline queue.
"""
import base64, json, os, zlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LUG=os.path.join(ROOT,"rivals/lugovoy_schedule.json")
lug=json.load(open(LUG))
assert len(lug)==720
# pack lug for embedding
raw=json.dumps(lug, separators=(",",":")).encode()
b85_lug=base64.b85encode(zlib.compress(raw,9)).decode()
print(f"lug {len(raw)} -> {len(b85_lug)}")

# Read current math agent as base for math part (we will embed math dispatch inline)
# Instead, construct hybrid wrapper directly
WRAPPER='''"""v50 Hybrid Math — 120-step Lugovoy opening + 600-step exact-math engine."""
import base64, copy, json, math, zlib, collections
_LUG_B85="@@LUG@@"
_LUG=json.loads(zlib.decompress(base64.b85decode(_LUG_B85)).decode())
# ── StateLedger exact ──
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
        return {"seat":seat,"step":step,"farm":farm,"opp":opp,"shed":priv.get("shed",{})or {},"seeds":priv.get("seeds",{})or {},"invs":priv.get("inventories",[])or [],"inv":market.get("inventory",{})or {},"prices":market.get("prices",{})or {},"shops":town.get("unlocked_shops",[])or [],"day":int(obs.get("day",step//24)or 0),"hour":int(obs.get("hour",step%24)or 0)}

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
def opp_scale(s,it):
    d=SUPPLY.get(it)
    if not d: return 1.0
    k,n=d
    mine=cnt(s["farm"],k,n); theirs=cnt(s["opp"],k,n)
    if mine<=0: return 1.0 if theirs>0 else 0.0
    return max(0.0,min(2.0,theirs/float(mine)))

class Market:
    RF={"WHEAT":0.55,"CARROT":0.5,"TOMATO":0.5,"STRAWBERRY":0.45,"MELON":0.4,"EGG":0.5,"MILK":0.45,"WOOL":0.4,"FERTILIZER":0.5}
    RS=576; RE=716; PRESS=82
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
        ahead=(shed+stand)*(1+opp_scale(s,it))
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

# ── Farm dispatch (math, deadline queue) ──
def shed_access(sz): h=sz//2; return [(h-1,h-1),(h,h-1),(h-1,h),(h,h)]
def move(pos,tgt,tiles):
    x,y=pos; tx,ty=tgt; cand=[]
    if tx<x: cand.append(("WEST",(x-1,y)))
    if tx>x: cand.append(("EAST",(x+1,y)))
    if ty<y: cand.append(("NORTH",(x,y-1)))
    if ty>y: cand.append(("SOUTH",(x,y+1)))
    n=len(tiles)
    for op,(nx,ny) in cand:
        if 0<=nx<n and 0<=ny<n and tiles[ny][nx]!="LOCKED": return [op]
    return ["PASS"]

def farm_dispatch(s):
    farm=s["farm"]; tiles=farm.get("tiles",[])or []; sz=len(tiles) if tiles else 10
    shed_pos=set(shed_access(sz))
    units=[farm.get("farmer",[0,0]), *list(farm.get("hands",[])or [])]
    invs=list(s["invs"] or []); invs+= [{} for _ in range(len(units)-len(invs))]
    weeds=[(x,y) for y,row in enumerate(tiles) for x,t in enumerate(row or []) if isinstance(t,dict) and t.get("kind")=="WEED"]
    harvest=[(x,y) for y,row in enumerate(tiles) for x,t in enumerate(row or []) if isinstance(t,dict) and int(t.get("yield_units",0)or 0)>0]
    feed=[]; care=[]; fert=[]
    for y,row in enumerate(tiles):
        for x,t in enumerate(row or []):
            if isinstance(t,dict) and t.get("kind") in ("PASTURE","COOP") and t.get("animal"):
                if not t.get("fed_today"): feed.append((x,y))
                if not t.get("cared_today"): care.append((x,y))
                if t.get("fertilizer_available"): fert.append((x,y))
    empty=[(x,y) for y,row in enumerate(tiles) for x,t in enumerate(row or []) if t is None]
    actions=[]; ch=set(); cw=set(); ce=set()
    for idx,(pos_raw,inv) in enumerate(zip(units,invs)):
        pos=tuple(pos_raw); x,y=pos
        tile=None
        if 0<=y<sz and 0<=x<sz:
            try: tile=tiles[y][x]
            except: tile="LOCKED"
        load=sum(max(0,int(v or 0)) for v in (inv or {}).values()) if isinstance(inv,dict) else 0
        invd=inv if isinstance(inv,dict) else {}
        if isinstance(tile,dict) and tile.get("kind")=="WEED" and load==0:
            actions.append(["DIG"]); continue
        if isinstance(tile,dict) and tile.get("kind")=="PLANT" and int(tile.get("consecutive_unwatered",0)or 0)>=1 and not tile.get("watered_today"):
            actions.append(["WATER"]); continue
        if isinstance(tile,dict) and tile.get("kind") in ("PASTURE","COOP") and tile.get("animal") and int(tile.get("consecutive_unfed",0)or 0)>=1 and not tile.get("fed_today") and int(invd.get("WHEAT",0)or 0)>0:
            actions.append(["FEED"]); continue
        if isinstance(tile,dict) and tile.get("kind")=="PLANT" and not tile.get("watered_today"):
            actions.append(["WATER"]); continue
        if isinstance(tile,dict) and tile.get("kind") in ("PASTURE","COOP") and tile.get("animal") and not tile.get("fed_today") and int(invd.get("WHEAT",0)or 0)>0:
            actions.append(["FEED"]); continue
        if isinstance(tile,dict) and tile.get("kind") in ("PASTURE","COOP") and tile.get("animal") and not tile.get("cared_today"):
            actions.append(["CARE"]); continue
        if isinstance(tile,dict) and int(tile.get("yield_units",0)or 0)>0:
            if tile.get("kind")=="PLANT" or tile.get("animal"):
                actions.append(["HARVEST"]); continue
        if tile and isinstance(tile,dict) and tile.get("fertilizer_available"):
            actions.append(["COLLECT_FERTILIZER"]); continue
        if load>0 and pos in shed_pos:
            actions.append(["DROP"]); continue
        if load>0:
            tgt=min(shed_pos, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
            actions.append(move(pos,tgt,tiles)); continue
        if feed:
            have=int(s["shed"].get("WHEAT",0)or 0)
            if int(invd.get("WHEAT",0)or 0)==0 and have>0:
                tgt=min(shed_pos, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
                if pos in shed_pos: actions.append(["PICKUP","WHEAT",2]); continue
                else: actions.append(move(pos,tgt,tiles)); continue
            if int(invd.get("WHEAT",0)or 0)>0:
                tgt=min(feed, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
                if pos==tgt: actions.append(["FEED"]); continue
                else: actions.append(move(pos,tgt,tiles)); continue
        if harvest:
            avail=[p for p in harvest if p not in ch]
            if avail:
                tgt=min(avail, key=lambda q:(abs(q[0]-x)+abs(q[1]-y),q[1],q[0])); ch.add(tgt)
                actions.append(move(pos,tgt,tiles)); continue
        if fert:
            tgt=min(fert, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
            actions.append(move(pos,tgt,tiles)); continue
        if care:
            tgt=min(care, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
            if pos==tgt: actions.append(["CARE"]); continue
            else: actions.append(move(pos,tgt,tiles)); continue
        if empty:
            past_total=len([t for row in tiles for t in row or [] if isinstance(t,dict) and t.get("kind")=="PASTURE"])
            if past_total<8 and s["day"]<12 and len(empty)>5:
                tgt=min(empty, key=lambda q: abs(q[0]-x)+abs(q[1]-y))
                if pos==tgt: actions.append(["BUILD_PASTURE"]); continue
                else: actions.append(move(pos,tgt,tiles)); continue
            avail=[p for p in empty if p not in ce]
            if avail:
                tgt=min(avail, key=lambda q: abs(q[0]-x)+abs(q[1]-y)); ce.add(tgt)
                if pos==tgt:
                    seeds=s["seeds"]
                    if s["day"]<10 and int(seeds.get("WHEAT",0)or 0)>0: actions.append(["PLANT","WHEAT"])
                    elif s["day"]<14 and int(seeds.get("MELON",0)or 0)>0: actions.append(["PLANT","MELON"])
                    elif int(seeds.get("STRAWBERRY",0)or 0)>0: actions.append(["PLANT","STRAWBERRY"])
                    elif int(seeds.get("WHEAT",0)or 0)>0: actions.append(["PLANT","WHEAT"])
                    else: actions.append(["PASS"])
                else: actions.append(move(pos,tgt,tiles)); continue
        if weeds and load==0:
            avail=[p for p in weeds if p not in cw]
            if avail:
                tgt=min(avail, key=lambda q: abs(q[0]-x)+abs(q[1]-y)); cw.add(tgt)
                if pos==tgt: actions.append(["DIG"]); continue
                else: actions.append(move(pos,tgt,tiles)); continue
        if isinstance(tile,dict) and tile.get("kind")=="PLANT" and tile.get("fertilized_until_day",-1)<s["day"]:
            actions.append(["FERTILIZE"]); continue
        actions.append(["PASS"])
    return {"farmer":actions[0] if actions else ["PASS"], "hands":actions[1:]}

# ── Market planner ──
def plan_market(s):
    farm=s["farm"]; money=float(farm.get("money",0)or 0); orders=[]
    unlocked=len(farm.get("unlocked_quadrants",[])or [])
    LAND=[1000,2000,4000]
    if unlocked<4 and money>LAND[min(unlocked,2)]+800 and 30-s["day"]>=8:
        orders.append(["BUY_LAND"])
    # hires
    hires=int(farm.get("hires_today",0)or 0)
    def fib(n):
        a,b=1,1
        for _ in range(n): a,b=b,a+b
        return a
    nxt=fib(hires)
    tiles=farm.get("tiles",[])or []
    harvestable=sum(1 for row in tiles for t in row or [] if isinstance(t,dict) and int(t.get("yield_units",0)or 0)>0)
    desired=4 if s["day"]<5 else (6 if s["day"]<10 else min(12,4+harvestable//6+2))
    if hires<desired and money>nxt+100 and len(orders)<10:
        orders.append(["HIRE"])
    empty=sum(1 for row in tiles for t in row or [] if t is None)
    seeds=s["seeds"]
    if empty>5 and s["day"]<25:
        for crop,cost in [("WHEAT",10),("STRAWBERRY",100),("MELON",80)]:
            if int(seeds.get(crop,0)or 0)<4 and money>cost*2 and len(orders)<10:
                q=5 if crop=="WHEAT" else 3
                orders.append(["BUY_SEED",crop,q]); money-=cost*q
    past_empty=sum(1 for row in tiles for t in row or [] if isinstance(t,dict) and t.get("kind")=="PASTURE" and not t.get("animal"))
    shed=s["shed"]
    cows=cnt(farm,"animal","COW"); sheep=cnt(farm,"animal","SHEEP")
    if past_empty>0 and len(orders)<10:
        if cows<6 and money>500 and int(shed.get("COW",0)or 0)==0: orders.append(["BUY_ANIMAL","COW",1]); money-=400
        if sheep<6 and money>600 and int(shed.get("SHEEP",0)or 0)==0: orders.append(["BUY_ANIMAL","SHEEP",1]); money-=500
    total=cows+sheep+cnt(farm,"animal","GOOSE")
    have=int(shed.get("WHEAT",0)or 0)+sum(int(v.get("WHEAT",0)or 0) for v in s["invs"] if isinstance(v,dict))
    need=total*2-have
    if need>0 and s["day"]<29 and len(orders)<10 and money>50:
        orders.append(["BUY_PRODUCT","WHEAT", min(12,need+4)])
    return orders

def get_step(obs):
    raw=obs.get("step",None)
    if raw is not None: return int(raw or 0), False
    return int(obs.get("day",0)*24+obs.get("hour",0)), True

_SEATS={}
_HIRE=np=None
def agent(obs, config=None):
    try:
        step,server=get_step(obs)
        seat=1 if int(obs.get("player",0)or 0)==1 else 0
        s=SL.parse(obs)
        # ── opening 0-119: faithful Lugovoy schedule replay ──
        if step<120:
            A=_LUG[min(step+1 if server else step, len(_LUG)-1)] if server else _LUG[min(step,len(_LUG)-1)]
            base=copy.deepcopy(A)
            # hand align
            farm=s["farm"]; n=len(farm.get("hands",[])or [])
            hands=list(base.get("hands")or [])
            if len(hands)<n: hands+= [["PASS"]]*(n-len(hands))
            base["hands"]=hands[:n]
            # server warm-up fold
            if server and step==0:
                opening=_LUG[0] or {}
                merged=[list(o) for o in (opening.get("market")or [])]
                for o in (base.get("market")or []):
                    if len(merged)>=10: break
                    merged.append(list(o))
                base["market"]=merged[:10]
            # wheat guard
            shed=s["shed"]
            tot=sum(max(0,int(v or 0)) for v in shed.values() if isinstance(v,(int,float)))
            if tot>=99:
                mkt=[o for o in (base.get("market")or []) if isinstance(o,list) and o]
                buys=[o for o in mkt if o[0] in ("BUY_PRODUCT","BUY_SEED")]
                if buys:
                    sells=[o for o in mkt if o[0]=="SELL"]
                    if sells:
                        others=[o for o in mkt if o[0]!="SELL" and o not in buys]
                        sells.sort(key=lambda o: -int(o[2]) if len(o)>=3 else 0)
                        base["market"]=(sells+others+buys)[:10]
            return {"farmer":list(base.get("farmer")or ["PASS"]),"hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])],"market":[list(o) for o in (base.get("market")or [])][:10] }
        # ── math engine 120+ ──
        base_orders=plan_market(s)
        short=max(0, need_cash(base_orders,s["prices"])-float(s["farm"].get("money",0)or 0))
        sells=Market.sells(s, 10-len(base_orders), short)
        market=(sells+base_orders)[:10]
        farm_act=farm_dispatch(s)
        return {"farmer":farm_act["farmer"],"hands":farm_act["hands"],"market":market[:10]}
    except Exception:
        try:
            seat=1 if int(obs.get("player",0)or 0)==1 else 0
            farm=(obs.get("farms",[])or [{}])[seat]
            n=len(farm.get("hands",[])or [])
            return {"farmer":["PASS"],"hands":[["PASS"]]*n,"market":[]}
        except: return {"farmer":["PASS"],"hands":[],"market":[]}
def kaggle_submission_agent(obs, config=None):
    return agent(obs, config)
'''
out=WRAPPER.replace("@@LUG@@", b85_lug)
os.makedirs(os.path.join(ROOT,"build"), exist_ok=True)
open(os.path.join(ROOT,"build","main.py"),"w",encoding="utf-8").write(out)

compile(out, os.path.join(ROOT,"build","main.py"), "exec")
print(f"wrote hybrid {len(out)} chars")
