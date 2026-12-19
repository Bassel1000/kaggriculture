"""Bench v78: mirror, vs v77, vs v76, vs panel (c95, sheep-spar). Dumps bench_v78.json."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent, lug_agent

def load(path, name):
    return load_agent(path, name)

print("Loading agents...", flush=True)
v78 = load(ROOT / 'build' / 'main_v78.py', 'v78')
v77 = load(ROOT / 'build' / 'main_v77.py', 'v77')
v76 = load(ROOT / 'build' / 'main_v76.py', 'v76')
c95 = load(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Testing Mirror (Parity Check: must be 16/16 exact ties) ---", flush=True)
res = run_match(v78, v78, 'v78', 'v78mirror', seeds=8)
print('vs Mirror:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res
assert res['ties'] == 16, f"Mirror parity broken! Ties={res['ties']}"
print("MIRROR PARITY VERIFIED (16/16 exact ties).", flush=True)

print("\n--- 2. Testing vs v77 (Direct Predecessor) ---", flush=True)
res = run_match(v78, v77, 'v78', 'v77', seeds=8)
print('vs v77:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v77'] = res

print("\n--- 3. Testing vs v76 (Regression Check) ---", flush=True)
res = run_match(v78, v76, 'v78', 'v76', seeds=8)
print('vs v76:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v76'] = res

print("\n--- 4. Testing vs C95 Kernel (Crash Benchmark) ---", flush=True)
res = run_match(v78, c95, 'v78', 'c95', seeds=4)
print('vs C95:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 5. Testing vs Sheep Sparring Bot ---", flush=True)
res = run_match(v78, spar, 'v78', 'spar', seeds=4)
print('vs Spar:     avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v78.json', 'w'), indent=1)
print('\nWrote bench_v78.json successfully.', flush=True)
