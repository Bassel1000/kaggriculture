"""Bench v76: mirror, vs v75, vs panel (c95, sheep-spar, lug). Dumps bench_v76.json."""
import pathlib
import sys

ROOT = pathlib.Path(r'D:\Kaggle\Kaggriculture')
sys.path.insert(0, str(ROOT / 'scripts'))
from bench_panel import run_match, load_agent, lug_agent


def load(path, name):
    return load_agent(path, name)


v76 = load(ROOT / 'build' / 'main_v76.py', 'v76')
v75 = load(ROOT / 'build' / 'main_v75.py', 'v75')
c95 = load(ROOT / 'rivals' / 'kernels' / 'c95_main.py', 'c95')
spar = load(ROOT / 'rivals' / 'sheep_spar.py', 'spar')

import json
out = {}

res = run_match(v76, v76, 'v76', 'v76mirror', seeds=8)
print('vs Mirror:   avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['mirror'] = res

res = run_match(v76, v75, 'v76', 'v75', seeds=8)
print('vs v75:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['v75'] = res

res = run_match(v76, c95, 'v76', 'c95', seeds=4)
print('vs C95:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['c95'] = res

res = run_match(v76, spar, 'v76', 'spar', seeds=4)
print('vs Spar:     avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['spar'] = res

res = run_match(v76, lug_agent, 'v76', 'lug', seeds=4)
print('vs Lug:      avg %.0f vs %.0f | Margin: %+.0f | W-L-T: %d-%d-%d'
      % (res['avg_a'], res['avg_b'], res['avg_margin'],
         res['wins'][0], res['wins'][1], res['ties']), flush=True)
out['lug'] = res

json.dump(out, open(ROOT / 'bench_v76.json', 'w'), indent=1)
print('wrote bench_v76.json')
