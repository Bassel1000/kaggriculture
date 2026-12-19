"""Build v49: v48 anchor + c95 market-timing (feed5 + debt-split + clone front-run).

Same Crop-Dusta dual routes as v48, but adds the minimal proven market edge
from c95_main.py (3085 Elo):

  - feed5 opening (buy 5 WHEAT @ step0, never vs capital)
  - debt-tracked 1-turn split: pull up to WHEAT 10 / FERT 5 from next step's
    scheduled sell one turn early, repay by subtracting next turn (c94)
  - clone-aware premium front-run (MELON/STRAWBERRY/MILK/WOOL, horizon 1, confidence>=2)
  - C92 weed repair + wheat-guard

No reservation/RACE/LIFT/SBT - those are neutral/negative per docs/SPEC.
"""
import base64, json, os, zlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S0=os.path.join(ROOT,"rivals/schedules/crop_dusta_s0.json")
S1=os.path.join(ROOT,"rivals/schedules/crop_dusta_s1_145k.json")

def pack(p):
    raw=json.dumps(json.load(open(p)), separators=(",",":")).encode()
    b85=base64.b85encode(zlib.compress(raw,9)).decode()
    print(f"{os.path.basename(p)} {len(raw)} -> {len(b85)}")
    return b85
b85_s0=pack(S0); b85_s1=pack(S1)

WRAPPER='''"""v49: Crop-Dusta dual + c95 timing (feed5 + split 10/5 + clone front-run)."""
import base64, copy, json, zlib

_ROUTE_S0_B85="@@S0@@"
_ROUTE_S1_B85="@@S1@@"
_ACTIONS_S0=json.loads(zlib.decompress(base64.b85decode(_ROUTE_S0_B85)).decode())
_ACTIONS_S1=json.loads(zlib.decompress(base64.b85decode(_ROUTE_S1_B85)).decode())

# ---- c95 clone front-run ----
_SELLABLE=("STRAWBERRY","MELON","MILK","WOOL","EGG","TOMATO","CARROT","WHEAT","FERTILIZER")
_FRONT_HORIZON=1
_FRONT_ITEMS=("MELON","STRAWBERRY","MILK","WOOL")
_BASE_PRICE={"MELON":250,"STRAWBERRY":120,"MILK":160,"WOOL":200}
_GLUT_WEIGHT={"MELON":3.5,"STRAWBERRY":2.0,"MILK":2.0,"WOOL":3.2}
_LAST_STEP={0:-1,1:-1}
_CLONE_CONF={0:0,1:0}

def _get(o,k,d=None): return o.get(k,d) if isinstance(o,dict) else getattr(o,k,d)
def _seat(obs): return 1 if int(_get(obs,"player",0)or 0)==1 else 0
def _farm(obs,seat):
    farms=list(_get(obs,"farms",[])or [])
    return farms[seat] if seat < len(farms) else {}
def _actions(seat): return _ACTIONS_S1 if seat==1 else _ACTIONS_S0

def _pub_sig(farm):
    counts={k:0 for k in ("COW","SHEEP","GOOSE","WHEAT","CARROT","TOMATO","STRAWBERRY","MELON","PASTURE","COOP","WEED")}
    for row in _get(farm,"tiles",[])or []:
        for t in row or []:
            if not isinstance(t,dict): continue
            for kk in ("animal","crop","kind"):
                v=t.get(kk)
                if v in counts: counts[v]+=1; break
    pos=[_get(farm,"farmer",[0,0]), *list(_get(farm,"hands",[])or [])]
    return (len(_get(farm,"hands",[])or []), tuple(sorted(_get(farm,"unlocked_quadrants",[])or [])), tuple(sorted(tuple(p) for p in pos)), tuple(counts[k] for k in sorted(counts)))

def _sig_dist(a,b):
    d=abs(a[0]-b[0])+3*abs(len(a[1])-len(b[1]))+sum(abs(x-y) for x,y in zip(a[3],b[3]))
    if a[2]!=b[2]: d+=2
    return d

def _upd_clone(obs,step,seat):
    if step not in (4,24) and not (step>=48 and step%24==0): return
    farms=_get(obs,"farms",[])or []
    if len(farms)<2: return
    dist=_sig_dist(_pub_sig(farms[seat]), _pub_sig(farms[1-seat]))
    if dist<=1: _CLONE_CONF[seat]=min(8,_CLONE_CONF[seat]+1)
    elif dist<=4: _CLONE_CONF[seat]=max(0,_CLONE_CONF[seat]-1)
    else: _CLONE_CONF[seat]=max(0,_CLONE_CONF[seat]-3)

def _front_run(action,obs,step,seat):
    if _CLONE_CONF[seat]<2 or _FRONT_HORIZON<=0: return
    orders=list(action.get("market",[])or [])
    if len(orders)>=10: return
    already={}
    for o in orders:
        if isinstance(o,list) and len(o)>=3 and o[0]=="SELL": already[o[1]]=already.get(o[1],0)+max(0,int(o[2]or 0))
    ACTIONS=_actions(seat)
    planned={}
    end=min(len(ACTIONS), step+_FRONT_HORIZON+1)
    for fs in range(step+1,end):
        dist=fs-step
        for o in ACTIONS[fs].get("market",[])or []:
            if not (isinstance(o,list) and len(o)>=3 and o[0]=="SELL" and o[1] in _FRONT_ITEMS): continue
            item=o[1]; qty=max(0,int(o[2]or 0))
            if item not in planned: planned[item]=[dist,qty]
            else: planned[item][1]+=qty
    shed=_get(_get(obs,"private",{})or {},"shed",{})or {}
    prices=_get(_get(obs,"market",{})or {},"prices",{})or {}
    choices=[]
    for item,(dist,qty) in planned.items():
        avail=max(0,int(shed.get(item,0)or 0)-already.get(item,0))
        qty=min(avail,qty)
        if qty<=0: continue
        price=float(prices.get(item, _BASE_PRICE[item])or 0)
        prio= price*qty*_GLUT_WEIGHT[item] + (_FRONT_HORIZON+1-dist)*_BASE_PRICE[item]
        choices.append((prio,item,qty))
    if choices:
        _,it,qty=max(choices)
        orders.append(["SELL",it,qty])
        action["market"]=orders[:10]

def _term_liq(action,obs,step):
    if step<680: return
    shed=_get(_get(obs,"private",{})or {},"shed",{})or {}
    mkt=action.setdefault("market",[])
    already={o[1] for o in mkt if isinstance(o,list) and len(o)>=2 and o[0]=="SELL"}
    for it in _SELLABLE:
        qty=int(shed.get(it,0)or 0)
        if qty>0 and it not in already and len(mkt)<10:
            mkt.append(["SELL",it,qty])

# ---- helpers ----
_WEED_BLOCKED={"BUILD_PASTURE","BUILD_COOP","PLANT","PLACE"}
_weed_pending={}; _weed_last_step=-1; _weed_last_day=-1

def _align(a,n):
    h=list(a.get("hands")or [])
    if len(h)<n: h.extend([["PASS"]]*(n-len(h)))
    a["hands"]=[list(x or ["PASS"]) for x in h[:n]]
    return a
def _headroom(shed,cap=100):
    return max(0, cap - sum(max(0,int(v or 0)) for v in dict(shed or {}).values() if isinstance(v,(int,float))))
def _wheat_guard(action,shed):
    if _headroom(shed)>=2: return action
    mkt=[o for o in (action.get("market")or[]) if isinstance(o,list) and o]
    buys=[o for o in mkt if o[0] in ("BUY_PRODUCT","BUY_SEED")]
    if not buys: return action
    sells=[o for o in mkt if o[0]=="SELL"]
    if not sells: return action
    others=[o for o in mkt if o[0]!="SELL" and o not in buys]
    sells.sort(key=lambda o: -int(o[2]) if len(o)>=3 else 0)
    action["market"]=(sells+others+buys)[:10]
    return action
def _weed_repair(obs,action,step,seat):
    global _weed_pending,_weed_last_step,_weed_last_day
    day=int(_get(obs,"day", step//24)or 0)
    if step==0 or step<=_weed_last_step or day!=_weed_last_day:
        _weed_pending={}
    _weed_last_step=step; _weed_last_day=day
    farm=_farm(obs,seat)
    tiles=_get(farm,"tiles",[])or []
    positions=[_get(farm,"farmer",[0,0]), *list(_get(farm,"hands",[])or [])]
    ops=[action.get("farmer")or ["PASS"], *(action.get("hands")or [])]
    orig=len(ops)
    ops.extend([["PASS"]]*max(0,len(positions)-len(ops)))
    for ai,pos in enumerate(positions):
        sched=ops[ai] if isinstance(ops[ai],list) and ops[ai] else ["PASS"]
        pend=_weed_pending.get(ai)
        if pend:
            ops[ai]=pend.pop(0)
            if sched[0]!="PASS": pend.append(sched)
            if pend: _weed_pending[ai]=pend
            else: _weed_pending.pop(ai,None)
            continue
        if sched[0] in _WEED_BLOCKED:
            try:
                x,y=int(pos[0]),int(pos[1])
                tile=tiles[y][x]
                is_weed=isinstance(tile,dict) and tile.get("kind")=="WEED"
            except: is_weed=False
            if is_weed:
                ops[ai]=["DIG"]
                _weed_pending[ai]=[sched]
    keep=max(orig,len(positions))
    action["farmer"]=ops[0]; action["hands"]=ops[1:keep]
    return action

# ---- c94 split ----
_C94_OPENING="feed5"
_C94_ITEMS=("WHEAT","FERTILIZER")
_C94_CAPS={"WHEAT":10,"FERTILIZER":5}
_C94_START=120; _C94_STOP=715; _C94_HORIZON=1
_C94_DEBT={0:{},1:{}}
_C94_LAST={0:-1,1:-1}
def _c94_reset(obs,step):
    seat=_seat(obs)
    if step==0 or step<=_C94_LAST[seat]: _C94_DEBT[seat]={}
    _C94_LAST[seat]=step
    return seat
def _c94_opening(action,step):
    mkt=[list(o) for o in (action.get("market")or[])]
    if step==0 and _C94_OPENING in {"feed5","feed6"}:
        want=5 if _C94_OPENING=="feed5" else 6
        rest=[o for o in mkt if not (len(o)>=3 and o[0]=="BUY_PRODUCT" and o[1]=="WHEAT")]
        action["market"]=[["BUY_PRODUCT","WHEAT",want], *rest][:10]
    return action
def _c94_repay(action,debt):
    if not debt: return action
    out=[]
    for raw in action.get("market")or []:
        o=list(raw)
        if len(o)>=3 and o[0]=="SELL" and debt.get(o[1],0)>0:
            item=o[1]; qty=max(0,int(o[2]or 0)); red=min(qty, debt[item]); qty-=red; debt[item]-=red
            if qty<=0: continue
            o[2]=qty
        out.append(o)
    action["market"]=out
    return action
def _c94_split(action,obs,step,debt_sched,seat):
    fs=step+_C94_HORIZON
    ACTIONS=_actions(seat)
    if not _C94_ITEMS or step<_C94_START or step>=_C94_STOP or fs>=len(ACTIONS): return action
    # if clone threshold (0 disables)
    future={}
    for o in ACTIONS[fs].get("market",[])or []:
        if len(o)>=3 and o[0]=="SELL" and o[1] in _C94_ITEMS: future[o[1]]=future.get(o[1],0)+max(0,int(o[2]or 0))
    if not future: return action
    mkt=list(action.get("market")or [])
    if len(mkt)>=10: return action
    committed={}
    for o in mkt:
        if len(o)>=3 and o[0]=="SELL": committed[o[1]]=committed.get(o[1],0)+max(0,int(o[2]or 0))
    shed=_get(_get(obs,"private",{})or {},"shed",{})or {}
    for item in _C94_ITEMS:
        if len(mkt)>=10: break
        planned=future.get(item,0)
        cap=int(_C94_CAPS.get(item,planned)or planned)
        avail=max(0,int(shed.get(item,0)or 0)-committed.get(item,0))
        qty=min(planned,cap,avail)
        if qty<=0: continue
        mkt.append(["SELL",item,qty])
        due=debt_sched.setdefault(fs,{})
        due[item]=due.get(item,0)+qty
    action["market"]=mkt
    return action

_SEATS={}
def _fresh(): return {"last_step":-1}
def _exec_idx(step,server,A): return min(step+1,len(A)-1) if server else min(step,len(A)-1)

def agent(obs,config=None):
    try:
        raw=_get(obs,"step",None)
        server= raw is None
        step=(int(_get(obs,"day",0)or 0)*24+int(_get(obs,"hour",0)or 0)) if server else int(raw or 0)
        seat=_seat(obs)
        # clone profile
        if step==0 or step<=_LAST_STEP[seat]: _CLONE_CONF[seat]=0
        _LAST_STEP[seat]=step
        _upd_clone(obs,step,seat)
        st=_SEATS.get(seat)
        if st is None or step<st["last_step"] or step==0:
            _SEATS[seat]=_fresh(); st=_SEATS[seat]
            global _weed_pending,_weed_last_step,_weed_last_day
            _weed_pending={}; _weed_last_step=-1; _weed_last_day=-1
            _C94_DEBT[seat]={}; _C94_LAST[seat]=-1
        st["last_step"]=step
        ACTIONS=_actions(seat)
        idx=_exec_idx(step,server,ACTIONS)
        farm=_farm(obs,seat)
        n_hands=len(list(_get(farm,"hands",[])or []))

        # debt repay first (uses obs step)
        c_seat=_c94_reset(obs,step)
        debt_sched=_C94_DEBT[c_seat]
        due=debt_sched.pop(step,{})
        # base action
        base=copy.deepcopy(ACTIONS[idx]or {})
        action={"farmer":list(base.get("farmer")or ["PASS"]), "hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])], "market":[list(o) for o in (base.get("market")or [])]}
        # repay modifies action
        action=_c94_repay(action,due)
        if due:
            carry=debt_sched.setdefault(step+1,{})
            for k,v in due.items():
                if v>0: carry[k]=carry.get(k,0)+v
        # opening
        action=_c94_opening(action,step)
        action=_align(action,n_hands)
        action=_weed_repair(obs,action,step,seat)
        action=_align(action,n_hands)
        # wheat guard
        shed=_get(_get(obs,"private",{})or {},"shed",{})or {}
        action=_wheat_guard(action,shed)
        # front-run (clone) before split - split will append after
        # terminal check
        if step>=717:
            # reuse c95 terminal controller? For dual routes we keep scheduled terminal; just ensure liquidate
            return _align(action,n_hands)
        _front_run(action,obs,step,seat)
        _term_liq(action,obs,step)
        # split (pull forward)
        action=_c94_split(action,obs,step,debt_sched,seat)
        return _align(action,n_hands)
    except Exception:
        try: n=len(list(_get(_farm(obs,_seat(obs)),"hands",[])or []))
        except: n=0
        return {"farmer":["PASS"],"hands":[["PASS"]]*n,"market":[]}

def kaggle_submission_agent(obs,config=None):
    return agent(obs,config)
'''
out=WRAPPER.replace("@@S0@@",b85_s0).replace("@@S1@@",b85_s1)
os.makedirs(os.path.join(ROOT,"build"),exist_ok=True)
# write as build/main.py AND also as build/main_v49.py for reference
open(os.path.join(ROOT,"build","main.py"),"w",encoding="utf-8").write(out)
open(os.path.join(ROOT,"build","main_v49.py"),"w",encoding="utf-8").write(out)

compile(out, os.path.join(ROOT,"build","main.py"), "exec")
print(f"wrote build/main.py v49 ({len(out)} chars) compiles OK")
