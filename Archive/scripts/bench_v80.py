"""Bench v80: mirror, vs v79, vs v77, vs panel (c95, sheep-spar)."""
import pathlib
import sys
import json

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent


def load(path, name):
    return load_agent(path, name)


print("Loading agents...", flush=True)
v80 = load(ROOT / 'build' / 'main_v80.py', 'v80')
v79 = load(ROOT / 'build' / 'main_v79.py', 'v79')
v77 = load(ROOT / 'build' / 'main_v77.py', 'v77')
c95 = load(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

print("\n--- 1. Mirror (must be 16/16 ties) ---", flush=True)
res = run_match(v80, v80, 'v80', 'v80mirror', seeds=8)
print('vs Mirror:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

print("\n--- 2. vs v79 (expect ties; pred dormant on equal herds) ---",
      flush=True)
res = run_match(v80, v79, 'v80', 'v79', seeds=8)
print('vs v79:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v79'] = res

print("\n--- 3. vs v77 ---", flush=True)
res = run_match(v80, v77, 'v80', 'v77', seeds=8)
print('vs v77:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v77'] = res

print("\n--- 4. vs C95 ---", flush=True)
res = run_match(v80, c95, 'v80', 'c95', seeds=4)
print('vs C95:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

print("\n--- 5. vs Sheep Spar (PREDATION FIRES) ---", flush=True)
res = run_match(v80, spar, 'v80', 'spar', seeds=4)
print('vs Spar:     avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

json.dump(out, open(ROOT / 'bench_v80.json', 'w'), indent=1)
print('\nWrote bench_v80.json successfully.', flush=True)
