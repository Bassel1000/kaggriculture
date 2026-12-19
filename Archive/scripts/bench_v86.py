"""Bench v86: mirror safety, vs v85 (tomato/dump delta), panel, fire scan."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent

print("Loading agents...", flush=True)
v86 = load_agent(ROOT / 'build' / 'main_v86.py', 'v86')
v85 = load_agent(ROOT / 'build' / 'main_v85.py', 'v85')
c95 = load_agent(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load_agent(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Mirror v86 vs v86 ---", flush=True)
res = run_match(v86, v86, 'v86', 'v86mirror', seeds=8)
print('vs Mirror: avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

print("\n--- 2. v86 vs v85 ---", flush=True)
res = run_match(v86, v85, 'v86', 'v85', seeds=8)
print('vs v85:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v85'] = res

print("\n--- 3. vs C95 ---", flush=True)
res = run_match(v86, c95, 'v86', 'c95', seeds=4)
print('vs C95:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 4. vs Sheep Spar ---", flush=True)
res = run_match(v86, spar, 'v86', 'spar', seeds=4)
print('vs Spar:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v86.json', 'w'), indent=1)
print('\nWrote bench_v86.json', flush=True)
