import kaggle_environments, importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ['kaggle_submission_agent', '_kaggle_submission_entrypoint', 'agent']:
        if hasattr(mod, attr): return getattr(mod, attr)

ag_57 = load('build/main_v57.py', 'v57')
ag_b = load('rivals/boatlee/boatlee_v21_decoded.py', 'b')
ag_56 = load('build/main_v56.py', 'v56')
ag_c95 = load('rivals/kernels/c95_main.py', 'c95')

print("Testing v57 vs Boatlee (Seed 0)...")
env = kaggle_environments.make('kaggriculture', configuration={'episodeSteps': 720, 'seed': 0, 'townCenterSellInterval': 24, 'townShopSellInterval': 4})
s0 = env.run([ag_57, ag_b])
print("Seat 0 v57 vs Seat 1 Boatlee:", s0[-1][0].reward, s0[-1][1].reward)

s1 = env.run([ag_b, ag_57])
print("Seat 0 Boatlee vs Seat 1 v57:", s1[-1][0].reward, s1[-1][1].reward)

print("\nTesting v57 vs v56 (Seed 0)...")
s2 = env.run([ag_57, ag_56])
print("Seat 0 v57 vs Seat 1 v56:", s2[-1][0].reward, s2[-1][1].reward)

s3 = env.run([ag_56, ag_57])
print("Seat 0 v56 vs Seat 1 v57:", s3[-1][0].reward, s3[-1][1].reward)

print("\nTesting v57 vs C95 (Seed 0)...")
s4 = env.run([ag_57, ag_c95])
print("Seat 0 v57 vs Seat 1 C95:", s4[-1][0].reward, s4[-1][1].reward)

print("\nTesting v57 vs v57 Mirror (Seed 0)...")
s5 = env.run([ag_57, ag_57])
print("Seat 0 v57 vs Seat 1 v57:", s5[-1][0].reward, s5[-1][1].reward)

