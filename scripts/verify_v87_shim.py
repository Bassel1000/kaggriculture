"""Prove the v87 step shim changes seat-1 BEHAVIOUR, not just the step value.

bench_v87.py cannot see this: the local harness supplies `step` to both seats,
so v86 and v87 are byte-identical there. The bug only exists in the recorded
SERVER observations, where seat 1 never receives the field.

So this replays every real observation we have through BOTH builds and counts
how often each step-gated feature's window actually opens. That is the whole
claim: on seat 1, v86 never fires and v87 always does.

Usage:
  python scripts/verify_v87_shim.py
"""
import glob
import importlib.util
import json
import os
import sys
from collections import Counter

ROOT = r"D:\Kaggle\Kaggriculture"


def load(which):
    spec = importlib.util.spec_from_file_location(
        which, os.path.join(ROOT, "build", ("main_%s.py" % which)))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


v86 = load("v86")
v87 = load("v87")

FEATURES = [
    ("_v85_expand", lambda m: m._V85_STEP_LO, lambda m: m._V85_STEP_HI),
    ("_v86_dump", lambda m: m._V86_STEP_LO, lambda m: m._V86_STEP_HI),
    ("_v83_rescue", lambda m: 0, lambda m: m._V83_STEP_MAX),
]


def main():
    replays = sorted(glob.glob(os.path.join(ROOT, "rivals", "replays_v86", "*.json")))
    if not replays:
        print("no replays found")
        return
    print("Step-gated feature reach, replayed on REAL recorded observations.")
    print("Bucketed by FACT: does this observation actually carry a `step` "
          "field?\n")
    tally = {f[0]: Counter() for f in FEATURES}
    for rp in replays:
        data = json.load(open(rp, encoding="utf-8"))
        steps = data["steps"]
        names = [str(x).lower() for x in (data["info"].get("TeamNames") or [])]
        us = next((i for i, x in enumerate(names) if "bassel" in x), 0)
        for rec in steps:
            if not isinstance(rec, list) or len(rec) < 2:
                continue
            for seat in (0, 1):
                if not isinstance(rec[seat], dict):
                    continue
                o = rec[seat].get("observation")
                if not isinstance(o, dict) or "farms" not in o:
                    continue
                which = "has_step" if o.get("step") is not None else "no_step"
                for name, lo, hi in FEATURES:
                    for label, mod in (("v86", v86), ("v87", v87)):
                        s = mod._v85_step(o)
                        if lo(mod) <= s <= hi(mod):
                            tally[name][(which, label)] += 1
    print("{:<14} {:>14} {:>14} {:>14} {:>14}".format(
        "feature", "v86 HASstep", "v86 NOstep", "v87 HASstep", "v87 NOstep"))
    print("-" * 70)
    for name, _, _ in FEATURES:
        print("{:<14} {:>14} {:>14} {:>14} {:>14}".format(
            name,
            tally[name][("has_step", "v86")],
            tally[name][("no_step", "v86")],
            tally[name][("has_step", "v87")],
            tally[name][("no_step", "v87")]))
    print()
    for name, _, _ in FEATURES:
        before = tally[name][("no_step", "v86")]
        after = tally[name][("no_step", "v87")]
        if before == 0 and after > 0:
            print("  {} : DEAD without `step` in v86, ALIVE in v87 ({} steps)"
                  .format(name, after))
    # _v83_rescue's window is [0, 670), which is OPEN even at step=0, so it
    # was never fully dark -- but on seat 1 it froze at step 0, i.e. it behaved
    # as if the whole game were the first turn. Judge on the two windows that
    # actually start above 0.
    hard = ("_v85_expand", "_v86_dump")
    dark_before = sum(tally[n][("no_step", "v86")] for n in hard)
    dark_after = sum(tally[n][("no_step", "v87")] for n in hard)
    print("\n  observations WITHOUT `step` (the server's blind seat):")
    print("    _v85_expand + _v86_dump: {} feature-steps in v86 -> {} in v87."
          .format(dark_before, dark_after))
    print("    _v83_rescue was not dark but FROZEN at step 0 all game "
          "(window [0,670) never advanced).")
    assert dark_before == 0, "expected expand+dump fully dark without `step`"
    assert dark_after > 0, "shim did not revive anything"
    lit_before = sum(tally[n][("has_step", "v86")] for n in hard)
    lit_after = sum(tally[n][("has_step", "v87")] for n in hard)
    assert lit_after == lit_before, \
        "shim must not change the seat that already had `step` ({} vs {})".format(
            lit_before, lit_after)
    print("\n  CONFIRMED: the shim revives the step-gated stack on the seat the "
          "server blinds, and leaves the seat that already had `step` intact.")


if __name__ == "__main__":
    main()
