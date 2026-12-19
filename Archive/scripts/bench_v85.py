"""Bench v85: mirror safety, vs v84, panel."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent

print("Loading agents...", flush=True)
v85 = load_agent(ROOT / 'build' / 'main_v85.py', 'v85')
v84 = load_agent(ROOT / 'build' / 'main_v84.py', 'v84')
c95 = load_agent(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load_agent(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Mirror v85 vs v85 ---", flush=True)
res = run_match(v85, v85, 'v85', 'v85mirror', seeds=8)
print('vs Mirror: avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

print("\n--- 2. v85 vs v84 ---", flush=True)
res = run_match(v85, v84, 'v85', 'v84', seeds=8)
print('vs v84:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v84'] = res

print("\n--- 3. vs C95 ---", flush=True)
res = run_match(v85, c95, 'v85', 'c95', seeds=4)
print('vs C95:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 4. vs Sheep Spar ---", flush=True)
res = run_match(v85, spar, 'v85', 'spar', seeds=4)
print('vs Spar:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v85.json', 'w'), indent=1)
print('\nWrote bench_v85.json', flush=True)
