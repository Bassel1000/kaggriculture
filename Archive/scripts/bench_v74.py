"""Bench v74: mirror, vs v73, vs panel (c95, sheep-spar, lug). Dumps bench_v74.json."""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent, lug_agent


def load(path, name):
    return load_agent(path, name)


v74 = load(ROOT / 'build' / 'main_v74.py', 'v74')
v73 = load(ROOT / 'build' / 'main_v73.py', 'v73')
c95 = load(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

out = {}

res = run_match(v74, v74, 'v74', 'v74mirror', seeds=8)
print('vs Mirror:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

res = run_match(v74, v73, 'v74', 'v73', seeds=8)
print('vs v73:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v73'] = res

res = run_match(v74, c95, 'v74', 'c95', seeds=4)
print('vs C95:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

res = run_match(v74, spar, 'v74', 'spar', seeds=4)
print('vs Spar:     avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

res = run_match(v74, lug_agent, 'v74', 'lug', seeds=4)
print('vs Lug:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['lug'] = res

json.dump(out, open(ROOT / 'bench_v74.json', 'w'), indent=1)
print('wrote bench_v74.json')
