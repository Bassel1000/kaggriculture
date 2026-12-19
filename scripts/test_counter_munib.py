import kaggle_environments, importlib.util

spec = importlib.util.spec_from_file_location('boatlee', 'rivals/boatlee/boatlee_v21_decoded.py')
mb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mb)

ag_b = mb.agent
ag_moon = mb._MOON.agent
ag_munib = mb._MUNIB_FR.agent
ag_mutoy = mb._MUTOY.agent

for name, candidate in [("MOON", ag_moon), ("MUNIB", ag_munib), ("MUTOY", ag_mutoy)]:
    env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0, 'townCenterSellInterval': 24, 'townShopSellInterval': 4})
    s = env.run([candidate, ag_b])
    print(f"{name} (Seat 0) vs Boatlee (Seat 1): {s[-1][0].reward} vs {s[-1][1].reward}")
    s2 = env.run([ag_b, candidate])
    print(f"Boatlee (Seat 0) vs {name} (Seat 1): {s2[-1][0].reward} vs {s2[-1][1].reward}\n")
