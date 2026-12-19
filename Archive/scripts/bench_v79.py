"""Bench v79: mirror, vs v78, vs v77, vs panel (c95, sheep-spar). Dumps bench_v79.json."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent

def load(path, name):
    return load_agent(path, name)

print("Loading agents...", flush=True)
v79 = load(ROOT / 'build' / 'main_v79.py', 'v79')
v78 = load(ROOT / 'build' / 'main_v78.py', 'v78')
v77 = load(ROOT / 'build' / 'main_v77.py', 'v77')
c95 = load(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Mirror (v79 vs v79, expect ties; suppress/frontrun are deterministic) ---", flush=True)
res = run_match(v79, v79, 'v79', 'v79mirror', seeds=8)
print('vs Mirror:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

print("\n--- 2. vs v78 (direct predecessor) ---", flush=True)
res = run_match(v79, v78, 'v79', 'v78', seeds=8)
print('vs v78:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v78'] = res

print("\n--- 3. vs v77 ---", flush=True)
res = run_match(v79, v77, 'v79', 'v77', seeds=8)
print('vs v77:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v77'] = res

print("\n--- 4. vs C95 ---", flush=True)
res = run_match(v79, c95, 'v79', 'c95', seeds=4)
print('vs C95:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 5. vs Spar ---", flush=True)
res = run_match(v79, spar, 'v79', 'spar', seeds=4)
print('vs Spar:     avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v79.json', 'w'), indent=1)
print('\nWrote bench_v79.json successfully.', flush=True)
