"""Build v48: Crop-Dusta dual-route pure anchor.

Two 720-step schedules (seat 0 = sheep-heavy 7C/13S, seat 1 = cow-heavy 12C/2S)
embedded as b85 payloads, executed with ONLY:

  - server_mode step+1 calibration (verified on replays)
  - hand alignment
  - C92 weed repair (DIG + pending queue, recovers blocked PLANT/BUILD)
  - wheat-guard (sells-first when headroom<2)  -- identity-preserving in mirrors
  - NO reservation pricing, NO floor filter, NO SBT

This is the tie-bank anchor to recover from v47's 898. See STATE.md v38 verdict.
"""
import base64, json, os, zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S0_PATH = os.path.join(ROOT, "rivals/schedules/crop_dusta_s0.json")
S1_PATH = os.path.join(ROOT, "rivals/schedules/crop_dusta_s1_145k.json")

for p in (S0_PATH, S1_PATH):
    a = json.load(open(p))
    assert len(a)==720, f"{p} {len(a)}"

def pack(path):
    raw = json.dumps(json.load(open(path)), separators=(",",":")).encode()
    b85 = base64.b85encode(zlib.compress(raw,9)).decode()
    print(f"{os.path.basename(path)}: {len(raw)} -> {len(b85)} b85")
    return b85

b85_s0 = pack(S0_PATH)
b85_s1 = pack(S1_PATH)

WRAPPER = '''"""v48: Crop-Dusta dual-route pure anchor (7C/13S × 12C/2S).

3115 Elo pair from lb_top.json #1 Crop Dusta. No market manipulation; only
repairs that preserve mirror identity:
  - weed repair (C92 productive-route)
  - wheat-guard (headroom<2 sells-first, v38)
"""
import base64, copy, json, zlib

_ROUTE_S0_B85 = "@@S0@@"
_ROUTE_S1_B85 = "@@S1@@"
_ACTIONS_S0 = json.loads(zlib.decompress(base64.b85decode(_ROUTE_S0_B85)).decode())
_ACTIONS_S1 = json.loads(zlib.decompress(base64.b85decode(_ROUTE_S1_B85)).decode())

_WEED_BLOCKED = {"BUILD_PASTURE","BUILD_COOP","PLANT","PLACE"}
_weed_pending = {}
_weed_last_step = -1
_weed_last_day = -1

def _get(o,k,d=None):
    return o.get(k,d) if isinstance(o,dict) else getattr(o,k,d)

def _seat(obs): return 1 if int(_get(obs,"player",0)or 0)==1 else 0
def _farm(obs,seat):
    farms=list(_get(obs,"farms",[])or [])
    return farms[seat] if seat < len(farms) else {}
def _actions_for(seat): return _ACTIONS_S1 if seat==1 else _ACTIONS_S0

def _tile_at(farm,pos):
    try: return list(_get(farm,"tiles",[])or [])[int(pos[1])][int(pos[0])]
    except: return "LOCKED"

def _align(action,n):
    h=list(action.get("hands")or [])
    if len(h)<n: h.extend([["PASS"]]*(n-len(h)))
    action["hands"]=[list(x or ["PASS"]) for x in h[:n]]
    return action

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
    action["market"]= (sells+others+buys)[:10]
    return action

def _weed_repair(obs,action,step,seat):
    global _weed_pending,_weed_last_step,_weed_last_day
    day=int(_get(obs,"day", step//24) or 0)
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
            # tile at current position
            try:
                x,y=int(pos[0]),int(pos[1])
                tile=tiles[y][x]
                is_weed=isinstance(tile,dict) and tile.get("kind")=="WEED"
            except: is_weed=False
            if is_weed:
                ops[ai]=["DIG"]
                _weed_pending[ai]=[sched]
    keep=max(orig,len(positions))
    action["farmer"]=ops[0]
    action["hands"]=ops[1:keep]
    return action

_SEATS={}
def _fresh(): return {"last_step":-1}
def _exec_idx(step, server_mode, actions):
    return min(step+1, len(actions)-1) if server_mode else min(step, len(actions)-1)

def agent(obs, config=None):
    try:
        raw= _get(obs,"step",None)
        server_mode = raw is None
        step = (int(_get(obs,"day",0)or 0)*24 + int(_get(obs,"hour",0)or 0)) if server_mode else int(raw or 0)
        seat=_seat(obs)
        st=_SEATS.get(seat)
        if st is None or step<st["last_step"] or step==0:
            _SEATS[seat]=_fresh(); st=_SEATS[seat]
            # also reset weed state on new game
            global _weed_pending,_weed_last_step,_weed_last_day
            _weed_pending={}; _weed_last_step=-1; _weed_last_day=-1
        st["last_step"]=step
        ACTIONS=_actions_for(seat)
        idx=_exec_idx(step, server_mode, ACTIONS)
        farm=_farm(obs,seat)
        n_hands=len(list(_get(farm,"hands",[])or []))

        # base schedule action
        base=copy.deepcopy(ACTIONS[idx] or {})
        action={"farmer": list(base.get("farmer")or ["PASS"]), "hands":[list(h or ["PASS"]) for h in (base.get("hands")or [])], "market":[list(o) for o in (base.get("market")or [])]}

        # server warm-up fold (turn 0 consumed)
        if server_mode and step==0:
            opening=ACTIONS[0] or {}
            merged=[list(o) for o in (opening.get("market")or [])]
            for o in (base.get("market")or []):
                if len(merged)>=10: break
                merged.append(list(o))
            action["market"]=merged[:10]
        elif server_mode and step==1:
            # deferred market from schedule step 1 already handled via idx=2? keep for parity with c95
            pass

        action=_align(action,n_hands)
        # weed repair before wheat guard (so DIG doesn't lose a buy)
        action=_weed_repair(obs,action,step,seat)
        action=_align(action,n_hands)
        # wheat guard (v38) - only when headroom<2 and buys present
        shed=_get(_get(obs,"private",{})or {},"shed",{})or {}
        action=_wheat_guard(action,shed)
        return _align(action,n_hands)
    except Exception:
        try:
            n=len(list(_get(_farm(obs,_seat(obs)),"hands",[])or []))
        except: n=0
        return {"farmer":["PASS"],"hands":[["PASS"]]*n,"market":[]}

def kaggle_submission_agent(obs, config=None):
    return agent(obs, config)
'''

out = WRAPPER.replace("@@S0@@", b85_s0).replace("@@S1@@", b85_s1)
os.makedirs(os.path.join(ROOT,"build"), exist_ok=True)
out_path = os.path.join(ROOT,"build","main.py")
open(out_path,"w",encoding="utf-8").write(out)

compile(out, out_path, "exec")
print(f"wrote {out_path} ({len(out)} chars) compiles OK")
print("seat0 hires", sum(1 for a in json.load(open(S0_PATH)) for o in (a.get("market")or[]) if o[0]=="HIRE"))
print("seat1 hires", sum(1 for a in json.load(open(S1_PATH)) for o in (a.get("market")or[]) if o[0]=="HIRE"))
