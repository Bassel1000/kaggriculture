"""Build v75 d1-hire-hardened portfolio on the exact v74 artifact.

Delta ON TOP of build/main_v74.py (tapes byte-preserved; additive code only):
- New runtime wrapper `_d1hire_guard` (same style as `_wheat_guard`), called
  in `agent()` right after the step-0/1 warm-up merge, gated on the schedule
  index `idx == 20` (last day-0 seed buy, live step 21: [BUY_SEED WHEAT 2]).
  Iff projected day-1 EOD cash (after engine partial-fill) < $2 hire reserve,
  the market is dropped to [].
  Root cause (live v74 forensics, EPs 110034418 / 109779892, -$40-45k):
  v74's day-0 spend can leave ~$11 cash here; the engine partial-fills to 1
  seed ($10), leaving ~$1 at the day-1 EOD. Hire threshold is ~$2 ($1 buys 1
  hand, $2+ buys 3): only 1 of 3 day-1 hires lands -> 1 worker day-1 ->
  missed FEED/CARE -> cow death at the day-2 rollover (2S1C vs 2S2C) ->
  -3C/-1S mid-game -> -$40k finals. Skipping the buy leaves ~$11: all 3
  hires land, feed chain untouched (shed keeps all 3 wheat; a SELL-based
  variant was prototyped and REJECTED - it starves day-1 feed -> 2S1C in
  local self-play; a static unconditional trim was REJECTED - 0-16 vs v74
  locally via step-144 branch flips on healthy boards).
  Dormancy: healthy boards hold $38+ here (local $46), so the guard never
  fires for them (bit-identical actions -> mirror ties + v74 panel margins).
  Mirror-safe: deterministic function of (idx, own cash).

Also packages build/submission_v75.tar.gz (main.py arcname) + smoke test.
"""
import importlib.util
import os
import tarfile

import kaggle_environments

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "main_v74.py")
OUT = os.path.join(ROOT, "build", "main_v75.py")
TAR = os.path.join(ROOT, "build", "submission_v75.tar.gz")

GUARD_CODE = '''
_D1HIRE_ON = True       # v75 day-1 hire rescue (dormant unless thin cash)
_D1HIRE_IDX = 20        # schedule index of last day-0 seed buy (live step 21)
_D1HIRE_SEED = 10       # nominal wheat-seed price (partial-fill unit)
_D1HIRE_RESERVE = 2     # day-1 EOD cash needed for all 3 hires ($1 lands 1)


def _d1hire_guard(action, farm, idx):
    """v75: skip the last day-0 wheat-seed buy when the projected day-1 EOD
    cash cannot fund the day-1 hires. The engine partial-fills seed buys, so
    projected EOD = money - largest affordable multiple of seed price.
    Identity (returns action untouched) unless idx matches AND the market is
    exactly the scheduled seed buy AND projected EOD < reserve. Mirror-safe:
    pure function of own state."""
    if not _D1HIRE_ON or int(idx) != int(_D1HIRE_IDX):
        return action
    mkt = action.get("market") or []
    if mkt != [["BUY_SEED", "WHEAT", 2]]:
        return action
    try:
        money = float((farm or {}).get("money", 0) or 0)
    except (TypeError, ValueError):
        return action
    spend = 0
    if money >= 2 * _D1HIRE_SEED:
        spend = 2 * _D1HIRE_SEED
    elif money >= _D1HIRE_SEED:
        spend = _D1HIRE_SEED
    if money - spend >= _D1HIRE_RESERVE:
        return action
    if money < _D1HIRE_RESERVE and spend == 0:
        return action  # nothing affordable; skipping changes nothing
    action["market"] = []
    return action

'''

CALL_ANCHOR = """            action["market"] = merged[:10]

        action = _align_hands(action, n_hands)
        n_base_rows"""
CALL_REPLACEMENT = """            action["market"] = merged[:10]

        if _D1HIRE_ON:
            action = _d1hire_guard(action, farm, idx)
        action = _align_hands(action, n_hands)
        n_base_rows"""

FUNC_ANCHOR = "def _wheat_guard(action, farm, shed, exec_turn):"

src = open(SRC, "r", encoding="utf-8").read().replace("\r\n", "\n")

# v67 lesson: zero new collisions with stan core / wrapper names.
for name in ("_d1hire_guard", "_D1HIRE_ON", "_D1HIRE_IDX", "_D1HIRE_SEED",
             "_D1HIRE_RESERVE"):
    assert src.count(name) == 0, name
assert src.count(FUNC_ANCHOR) == 1
assert src.count(CALL_ANCHOR) == 1

out = src.replace(FUNC_ANCHOR, GUARD_CODE.strip("\n") + "\n\n\n" + FUNC_ANCHOR, 1)
out = out.replace(CALL_ANCHOR, CALL_REPLACEMENT, 1)

end_ds = out.find('"""', 3)
assert end_ds > 0
out = ('"""v75 d1-hire portfolio (gated seed-skip rescue) on v74 stack"""'
       + out[end_ds + 3:])

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(out)
compile(out, OUT, "exec")
print("Generated {} ({:,} bytes)".format(OUT, os.path.getsize(OUT)))

# Tapes must be byte-identical to v74 (guard is code-only).
import base64
import json
import zlib


def get_blob(text, var):
    marker = '_%s = "' % var
    i = text.find(marker)
    j = text.find('"', i + len(marker))
    return text[i + len(marker):j]


for var in ("ROUTE_B85", "TAPES_B85"):
    assert get_blob(src, var) == get_blob(out, var), var
print("blobs identical to v74: OK")

print("Verifying v75 entrypoints...")
spec = importlib.util.spec_from_file_location("v75_check", OUT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert hasattr(mod, "agent") and hasattr(mod, "kaggle_submission_agent") \
    and hasattr(mod, "_kaggle_submission_entrypoint")
assert mod._D1HIRE_ON and mod._D1HIRE_IDX == 20 and mod._D1HIRE_RESERVE == 2

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=True)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10
o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None
# Guard unit checks (pure function).
g = mod._d1hire_guard
W2 = {"market": [["BUY_SEED", "WHEAT", 2]]}
assert g(dict(W2), {"money": 11}, 20) == {"market": []}      # observed thin
assert g(dict(W2), {"money": 10.5}, 20) == {"market": []}    # EOD 0.5
assert g(dict(W2), {"money": 21}, 20) == {"market": []}      # full-buy trap
assert g(dict(W2), {"money": 46}, 20) == dict(W2)            # healthy
assert g(dict(W2), {"money": 12}, 20) == dict(W2)            # EOD 2 exact
assert g(dict(W2), {"money": 5}, 20) == dict(W2)             # buys 0, EOD 5
assert g(dict(W2), {"money": 1}, 20) == dict(W2)             # nothing to save
assert g(dict(W2), {"money": 5}, 21) == dict(W2)             # wrong idx
assert g({"market": [["HIRE"]]}, {"money": 0}, 20) == {"market": [["HIRE"]]}
print("Smoke passed (incl. guard unit checks + 2-arg server entrypoint).")

print(f"Packaging {TAR}...")
with tarfile.open(TAR, "w:gz") as tar:
    tar.add(OUT, arcname="main.py")
print(f"OK {TAR} ({os.path.getsize(TAR):,} bytes)")
