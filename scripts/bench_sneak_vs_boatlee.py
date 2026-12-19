import kaggle_environments, importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ['kaggle_submission_agent', '_kaggle_submission_entrypoint', 'agent']:
        if hasattr(mod, attr): return getattr(mod, attr)

ag_b = load('rivals/boatlee/boatlee_v21_decoded.py', 'b')
ag_56 = load('build/main_v56.py', 'v56')

def ag_sneak(obs, config=None):
    step = int(obs.get('day', 0) or 0) * 24 + int(obs.get('hour', 0) or 0)
    act = ag_56(obs, config)
    if step == 0:
        mkt = []
        for o in act.get('market', []):
            if o[0] == 'BUY_PRODUCT' and o[1] == 'WHEAT':
                mkt.append(['BUY_PRODUCT', 'WHEAT', 13])
            else:
                mkt.append(o)
        act['market'] = mkt
    return act

scores_sneak = []
scores_boatlee = []
wins = [0, 0]

for seed in range(4):
    for swap in (False, True):
        cfg = {'episodeSteps': 720, 'seed': seed, 'townCenterSellInterval': 24, 'townShopSellInterval': 4}
        env = kaggle_environments.make('kaggriculture', configuration=cfg)
        if swap:
            env.run([ag_b, ag_sneak])
            r_b, r_s = env.steps[-1][0].reward or 0, env.steps[-1][1].reward or 0
        else:
            env.run([ag_sneak, ag_b])
            r_s, r_b = env.steps[-1][0].reward or 0, env.steps[-1][1].reward or 0
        scores_sneak.append(r_s)
        scores_boatlee.append(r_b)
        if r_s > r_b: wins[0] += 1
        elif r_b > r_s: wins[1] += 1
        print(f"Seed {seed} (swap={swap}): Sneak ${r_s:,.0f} vs Boatlee ${r_b:,.0f} (Diff: ${r_s - r_b:+,.0f})")

avg_s = sum(scores_sneak) / len(scores_sneak)
avg_b = sum(scores_boatlee) / len(scores_boatlee)
print(f"\nTOTAL: Sneak {wins[0]}W - {wins[1]}L | Avg: ${avg_s:,.0f} vs ${avg_b:,.0f} | Margin: ${avg_s - avg_b:+,.0f}")
