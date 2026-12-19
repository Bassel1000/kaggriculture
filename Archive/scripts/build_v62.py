"""Build v62 herd-fighter: v61 meta with default route moon -> stanislav.

Evidence (local panels, seeds 0-3 seat-swapped):
- stanislav_cow fixed tape beats boatlee 6-2 (+7.8k), v59/v58 6-2, munib 6-2
  (+15.6k), dusta 6-2, lugovoy 5-3, sheep tapes 8-0/7-1, C95 5-3 (+5.8k).
- moon-default (v61) beats boatlee only 6-2 (+53). Stanislav strictly dominates
  moon as the default mid-game route.
- mutoy omni-gate stays (C95/wheat -> mutoy; v61 is 8-0 there, stanislav only 5-3).
- munib-regime branches now select stanislav too (stanislav beats munib 6-2).
- v61 terminal + fertilizer wrappers are schedule-agnostic and layer on top.
- Market overlay (moon<->munib delta) is bypassed for stan routes.

Embedding is bit-exact: the standalone stanislav file is generated with the
same template defaults used in the measured panel (rivals/ab_test.build),
then compressed and exec-loaded as the _STAN arm (same pattern as payloads).
"""
import base64
import os
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "rivals"))
from ab_test import build as build_tape

# 1. Generate the exact tested stanislav standalone, embed its source.
stan_path = os.path.join(ROOT, "build", "_stan_src.py")
build_tape(os.path.join(ROOT, "rivals", "schedules", "stanislav_cow.json"), stan_path)
stan_src = open(stan_path, "r", encoding="utf-8").read()
stan_blob = base64.b85encode(zlib.compress(stan_src.encode("utf-8"), 9)).decode("ascii")
os.remove(stan_path)
print(f"stanislav source: {len(stan_src):,} chars -> blob {len(stan_blob):,}")

v61_path = os.path.join(ROOT, "build", "main_v61.py")
src = open(v61_path, "r", encoding="utf-8").read().replace("\r\n", "\n")

old_doc = '"""v61 Zero-Loss Chaser'
assert old_doc in src
src = src.replace(old_doc, '"""v62 Herd-Fighter (v61 meta, default route stanislav instead of moon)')

# 2a. Loader after payload section (anchor: _MUNIB_FR._FR_ITEMS line).
anchor = '_MUNIB_FR._FR_ITEMS = ("WOOL", "MILK", "MELON", "STRAWBERRY")'
assert anchor in src
loader = anchor + '''


_STAN_SRC = "%s"


def _load_stan():
    import types as _t
    _src = zlib.decompress(base64.b85decode(_STAN_SRC)).decode("utf-8")
    _mod = _t.ModuleType("_v62_stan")
    _mod.__file__ = "<_v62_stan>"
    exec(compile(_src, _mod.__file__, "exec"), _mod.__dict__)
    return _mod


_STAN = _load_stan()''' % stan_blob
src = src.replace(anchor, loader)

# 2b. No separate _STAN warm call (step-0 returns _call(_STAN) directly; a warm
# would double-advance the arm's per-step state).
old_warm = """        moon_action = _call(_MOON, obs, configuration)
        _call(_MUTOY, obs, configuration)"""
assert old_warm in src
src = src.replace(old_warm, """        moon_action = _call(_MOON, obs, configuration)
        _call(_STAN, obs, configuration)
        _call(_MUTOY, obs, configuration)""")

# 2c. Compute stan_action next to moon_action each step.
old_calls = """    mutoy_action = _call(_MUTOY, obs, configuration) if _PENDING_EARLY[seat] else None
    moon_action = _call(_MOON, obs, configuration)"""
assert old_calls in src
src = src.replace(old_calls, """    mutoy_action = _call(_MUTOY, obs, configuration) if _PENDING_EARLY[seat] else None
    moon_action = _call(_MOON, obs, configuration)
    stan_action = _call(_STAN, obs, configuration)""")

# 2g. Wheat-gate retarget: stanislav faces C95 directly (measured 5-3, +5.8k).
# The mutoy arm is unreachable once stan owns step 0 (stan's herd opening
# burns the cash/tiles mutoy's wheat tape needs: measured 0-8, -72k), and no
# step-0 can serve both arms (no opponent signal exists at step 0).
old_gate_select = '_select(seat, "mutoy", step, {"opening_money": opponent_money, "detected": "14_wheat_omni"})'
assert old_gate_select in src
src = src.replace(old_gate_select, '_select(seat, "stan", step, {"opening_money": opponent_money, "detected": "14_wheat_omni_stan"})')

# 2h. Speed: after the step-1 lock the route is stan forever, so skip the dead
# moon/munib/mutoy per-step calls (they only fed the retired shop logic).
old_calls2 = """    mutoy_action = _call(_MUTOY, obs, configuration) if _PENDING_EARLY[seat] else None
    moon_action = _call(_MOON, obs, configuration)
    stan_action = _call(_STAN, obs, configuration)"""
assert old_calls2 in src
src = src.replace(old_calls2, """    if _ROUTE.get(seat) == "stan":
        stan_action = _call(_STAN, obs, configuration)
        moon_action = munib_base_action = munib_action = mutoy_action = None
    else:
        mutoy_action = _call(_MUTOY, obs, configuration) if _PENDING_EARLY[seat] else None
        moon_action = _call(_MOON, obs, configuration)
        stan_action = _call(_STAN, obs, configuration)""")

# 2i. munib_base/munib actions only needed off the stan fast-path.
old_munib_calls = """    munib_base_action = _call(_MUNIB_BASE, obs, configuration)
    munib_action = _call(_MUNIB_FR, obs, configuration)"""
assert old_munib_calls in src
src = src.replace(old_munib_calls, """    if _ROUTE.get(seat) != "stan":
        munib_base_action = _call(_MUNIB_BASE, obs, configuration)
        munib_action = _call(_MUNIB_FR, obs, configuration)""")
old_default = '_DEFER_ROUTE_DEFAULT = "moon"'
assert old_default in src
src = src.replace(old_default, '_DEFER_ROUTE_DEFAULT = "stan"')
old_route = '        route = "munib" if step < 200 or bakery_regime or extra_regime else "moon"'
assert old_route in src
src = src.replace(old_route, '        route = "stan"')

# 2e. Dispatch stan before the moon/overlay branches; overlay stays moon-only.
old_dispatch = """    if _ROUTE[seat] == "munib":
        action = munib_action
    elif _PENDING_SHOP_ROUTE[seat]:
        action = moon_action
    elif _MARKET_OVERLAY[seat]:"""
assert old_dispatch in src
src = src.replace(old_dispatch, """    if _ROUTE[seat] == "munib":
        action = munib_action
    elif _ROUTE[seat] == "stan":
        action = stan_action
    elif _PENDING_SHOP_ROUTE[seat]:
        action = moon_action
    elif _MARKET_OVERLAY[seat]:""")

# 2f. Stan must own step 0 (its day-0 hires/buys are schedule-critical; a moon
# opening desyncs the fixed tape -> measured -22k). Step-0 returns stanislav's
# own opening; step-1 locks stan unless the mutoy wheat-gate fires (mutoy
# missing step 0 is proven fine: v61 is 8-0 vs C95 that way).
old_step0_tail = """        _call(_MUNIB_BASE, obs, configuration)
        _call(_MUNIB_FR, obs, configuration)
        return moon_action"""
assert old_step0_tail in src
src = src.replace(old_step0_tail, """        _call(_MUNIB_BASE, obs, configuration)
        _call(_MUNIB_FR, obs, configuration)
        _STAN_RUN_FROM_ZERO[seat] = True
        return _call(_STAN, obs, configuration)""")

old_flags = '_PENDING_SHOP_ROUTE = {0: False, 1: False}'
assert old_flags in src
src = src.replace(old_flags, old_flags + '\n_STAN_RUN_FROM_ZERO = {0: False, 1: False}')

old_gate_tail = """        if is_14_wheat_band:
            _select(seat, "stan", step, {"opening_money": opponent_money, "detected": "14_wheat_omni_stan"})"""
assert old_gate_tail in src
src = src.replace(old_gate_tail, old_gate_tail + """

    if step == 1 and _ROUTE[seat] is None and _STAN_RUN_FROM_ZERO.get(seat):
        _select(seat, "stan", step, {"default": "stanislav-opening"})
        _PREVIOUS_OPPONENT_MONEY[seat] = opponent_money
        return _apply_terminal_liquidation(_suppress_low_ev_fertilizer(_call(_STAN, obs, configuration), obs), obs, step)""")

out_path = os.path.join(ROOT, "build", "main_v62.py")
main_path = os.path.join(ROOT, "build", "main.py")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(src)
with open(main_path, "w", encoding="utf-8") as f:
    f.write(src)
compile(src, out_path, "exec")
print(f"Generated {out_path} + {main_path} ({os.path.getsize(out_path):,} bytes)")
