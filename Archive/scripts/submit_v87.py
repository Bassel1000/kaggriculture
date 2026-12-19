"""Submit v87 pasture-ramp + fixed placement gate to Kaggle."""
import importlib.util
import os
import shutil
import time

import kaggle_environments
from kaggle.api.kaggle_api_extended import KaggleApi

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
competition = "kaggriculture"
main_path = os.path.join(ROOT, "build", "main_v87.py")
live_main = os.path.join(ROOT, "build", "main.py")
submission_tar = os.path.join(ROOT, "build", "submission_v87.tar.gz")
message = ("v87: STEP SHIM. The server withholds observation['step'] from the "
           "SEAT-1 agent (measured: present 5760/5760 for seat 0, absent "
           "5760/5760 for seat 1), so every step-gated feature in the v83-v86 "
           "stack silently ran dead all game when we drew seat 1: v85 "
           "expansion (window 48-600) and v86 terminal fert dump (648-719) "
           "never fired, and v83 feed rescue froze at step 0. Live cost on "
           "56648082: seat 0 +$25,663/game (13g) vs seat 1 +$169/game (7g). "
           "Fix: prefer obs['step'], else derive day*24+hour, which reproduces "
           "the step index exactly (verified on 8640 real observations, error "
           "0). Seat 0 path bit-identical. No other logic changed.")

assert os.path.exists(submission_tar), "tarball missing -- rebuild first"

# The v72 lesson: verify the archive really carries the artifact we just built.
import tarfile  # noqa: E402
with tarfile.open(submission_tar) as tar:
    names = tar.getnames()
    assert names == ["main.py"], "tar contents: %s" % names
    packed = tar.extractfile("main.py").read()
assert packed == open(main_path, "rb").read(), "tar/disk mismatch -- stale archive"
print("Archive verified: main.py, %d bytes, matches build artifact."
      % len(packed))

print("Verifying v87 entrypoints...")
spec = importlib.util.spec_from_file_location("v87_check", main_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
for ep in ("agent", "kaggle_submission_agent", "_kaggle_submission_entrypoint"):
    assert hasattr(mod, ep), "missing entrypoint " + ep
assert mod._V87_ON is True
assert mod._V85_EXPAND_ON is True and mod._V86_DUMP_ON is True
assert mod._V83_RESCUE_ON is True
assert mod._V83_STEP is mod._v85_step, "v83 must use the shimmed step"

env = kaggle_environments.make("kaggriculture",
                               configuration={"episodeSteps": 10, "seed": 0},
                               debug=False)
env.run([mod.agent, mod.agent])
assert len(env.steps) >= 10

# server-style obs: single farm in the list, no `step` on some turns
o = {"player": 0, "step": 0, "day": 0, "hour": 0,
     "farms": [{"money": 3000, "tiles": [[None] * 10 for _ in range(10)],
                "farmer": [4, 4], "hands": [], "unlocked_quadrants": ["NW"],
                "hires_today": 0}],
     "private": {"shed": {}, "seeds": {}, "inventories": [{}]},
     "market": {"prices": {}}, "town": {"unlocked_shops": []}}
assert mod.kaggle_submission_agent(o, None)["market"] is not None
print("Smoke passed (incl. 2-arg server entrypoint).")

print("Promoting %s -> %s..." % (main_path, live_main))
shutil.copyfile(main_path, live_main)
print("Promoted.")

token_path = os.path.expanduser("~/.kaggle/access_token")
if os.path.exists(token_path):
    os.environ["KAGGLE_API_TOKEN"] = open(token_path).read().strip()

api = KaggleApi()
api.authenticate()
print("Authenticated.")

print("Submitting %s..." % submission_tar)
api.competition_submit(submission_tar, message, competition)
print("Sent. Polling status...")
for attempt in range(60):
    time.sleep(10)
    subs = api.competition_submissions(competition)
    if not subs:
        continue
    latest = subs[0]
    print("Attempt %d: Ref=%s | Status=%s"
          % (attempt + 1, latest.ref, latest.status), flush=True)
    if str(latest.status).endswith("COMPLETE") or str(latest.status).endswith("SUCCESS"):
        print("\nSUCCESS: v87 COMPLETE and active!")
        break
    if str(latest.status).endswith("ERROR") or str(latest.status).endswith("FAILED"):
        print("\nFAILED: %s" % latest.error_description)
        raise SystemExit(1)
