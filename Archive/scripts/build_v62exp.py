"""Build v62-exp: v61 + widened Moon preempt clone-gate (reversible experiment).

Hypothesis (from 5 live blowout replays): Moon's front-running (_preempt_shift,
_PREEMPT_START=120.._PREEMPT_STOP=680) is gated by _clone_distance <=
_PREEMPT_MAX_CLONE_DISTANCE (6). In every blowout, live distance runs 11-55
through mid-game, so our market defense is OFF exactly when premium-heavy
opponents dump. Widening the gate to infinity lets evidence-based
front-running (still floored at $1, still debt-repaid, still premium-only)
fire vs divergent strategies.

Patch mechanism: single constant flip on the loaded payload (same technique
as prior builds, but a value change — no logic rewrite, unlike v60's
weed-repair disaster). Revert = delete the 3 added lines.
"""
import hashlib
import os
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v61_path = os.path.join(ROOT, "build", "main_v61.py")
src = open(v61_path, "r", encoding="utf-8").read().replace("\r\n", "\n")

anchor = '_MUNIB_FR._FR_ITEMS = ("WOOL", "MILK", "MELON", "STRAWBERRY")'
assert anchor in src, "anchor not found in main_v61.py"
patch = anchor + '''


# v62-exp: allow evidence-based premium front-running vs divergent (non-clone)
# opponents. Native value 6 disables preempt in every live blowout (measured
# clone distance 11-55 mid-game). All other preempt safeguards stay intact:
# $1-floor skip, premium-only items, debt repayment, 120-680 window.
_MOON._PREEMPT_MAX_CLONE_DISTANCE = 10 ** 9'''
src = src.replace(anchor, patch)

old_doc = '"""v61 Zero-Loss Chaser'
assert old_doc in src, "docstring not found"
src = src.replace(old_doc, '"""v62-exp Preempt-Gate Experiment (v61 + infinite clone gate)')

out_path = os.path.join(ROOT, "build", "main_v62exp.py")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(src)

compile(src, out_path, "exec")
print(f"Generated {out_path} ({os.path.getsize(out_path):,} bytes)")
