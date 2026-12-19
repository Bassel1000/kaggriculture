"""Bench v84: mirror safety, vs v83 dormancy, panel, firing-board hunt."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent

print("Loading agents...", flush=True)
v84 = load_agent(ROOT / 'build' / 'main_v84.py', 'v84')
v83 = load_agent(ROOT / 'build' / 'main_v83.py', 'v83')
c95 = load_agent(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load_agent(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Mirror v84 vs v84 (expect ties / seat pattern like v83) ---", flush=True)
res = run_match(v84, v84, 'v84', 'v84mirror', seeds=8)
print('vs Mirror: avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

print("\n--- 2. v84 vs v83 (expect $0 ties if gate dormant locally) ---", flush=True)
res = run_match(v84, v83, 'v84', 'v83', seeds=8)
print('vs v83:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v83'] = res

print("\n--- 3. vs C95 ---", flush=True)
res = run_match(v84, c95, 'v84', 'c95', seeds=4)
print('vs C95:    avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 4. vs Sheep Spar ---", flush=True)
res = run_match(v84, spar, 'v84', 'spar', seeds=4)
print('vs Spar:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v84.json', 'w'), indent=1)
print('\nWrote bench_v84.json', flush=True)
