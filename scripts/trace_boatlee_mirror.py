import kaggle_environments, importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ['kaggle_submission_agent', '_kaggle_submission_entrypoint', 'agent']:
        if hasattr(mod, attr): return getattr(mod, attr)

ag_b = load('rivals/boatlee/boatlee_v21_decoded.py', 'b')

env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0, 'townCenterSellInterval': 24, 'townShopSellInterval': 4})
steps = env.run([ag_b, ag_b])

for d in range(0, 30, 3):
    st = d * 24
    m0 = steps[st][0]['observation']['farms'][0]['money']
    m1 = steps[st][1]['observation']['farms'][1]['money']
    print("Day %2d: P0 = $%7.0f | P1 = $%7.0f" % (d, m0, m1))
print("Final : P0 = $%7.0f | P1 = $%7.0f" % (steps[-1][0].reward, steps[-1][1].reward))
