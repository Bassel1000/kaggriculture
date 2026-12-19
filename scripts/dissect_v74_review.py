"""Compact state-based forensics for the five selected live v74 losses."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
review = json.loads((ROOT/'rivals/episodes/tmp/v74_review.json').read_text())

def obj(value):
    return json.loads(value) if isinstance(value, str) else value or {}

def census(farm):
    return dict(Counter(t['animal'] for row in farm['tiles'] for t in row
                        if isinstance(t, dict) and 'animal' in t))

out = []
for item in review['summary']['selected_replays']:
    eid, us = item['eid'], item['seat']
    replay = json.loads((ROOT/f'rivals/replays/v74/episode-{eid}-replay.json').read_text())
    steps = replay['steps']
    record = dict(eid=eid, us=us, info=replay['info'], statuses=replay['statuses'], margin=item['margin'], daily=[], early=[], differences=[])
    for t in [1, 24, 26, 48, 96, 144, 192, 240, 360, 480, 600, 696, 712, 719]:
        obs = [obj(steps[t][p]['observation']) for p in (us, 1-us)]
        states = []
        for o, p in zip(obs, (us, 1-us)):
            f = o['farms'][p]
            states.append(dict(money=f['money'], hands=len(f['hands']), herd=census(f), shed=o.get('private', {}).get('shed')))
        record['daily'].append(dict(t=t, shops=obs[0].get('town'), states=states, prices=obs[0]['market']['prices']))
    for t in range(1, 32):
        acts = [obj(steps[t][p]['action']) for p in (us, 1-us)]
        obs = [obj(steps[t][p]['observation']) for p in (us, 1-us)]
        record['early'].append(dict(t=t, money=[o['farms'][p]['money'] for o, p in zip(obs,(us,1-us))],
                                  hands=[len(o['farms'][p]['hands']) for o,p in zip(obs,(us,1-us))],
                                  market=[a.get('market') for a in acts]))
    for t in range(1, len(steps)):
        a, b = [obj(steps[t][p]['action']) for p in (us, 1-us)]
        if a != b:
            record['differences'].append(dict(t=t, market=[a.get('market'), b.get('market')],
                                             field_equal=all(a.get(k)==b.get(k) for k in ('farmer','hands'))))
    out.append(record)
    print('\nEP',eid, replay['info']['TeamNames'],'us',us,'margin',item['margin'], 'statuses',replay['statuses'])
    for d in record['daily']:
        print('t',d['t'], 'states',[(s['money'],s['hands'],s['herd']) for s in d['states']], 'shops',d['shops'])
    print('EARLY MARKET / CASH')
    for d in record['early']:
        if any(d['market']) or d['t'] in (24,25,26,27):
            print(d)
    print('first differences',record['differences'][:5])
(ROOT/'rivals/episodes/tmp/v74_forensics.json').write_text(json.dumps(out, indent=2))
