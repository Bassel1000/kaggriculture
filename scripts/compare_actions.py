import importlib.util

spec = importlib.util.spec_from_file_location('boatlee', 'rivals/boatlee/boatlee_v21_decoded.py')
mb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mb)

a1 = mb._MUTOY._ACTIONS
a2 = mb._MUNIB_FR._ACTIONS
print("len a1, a2:", len(a1), len(a2))
diffs = [i for i in range(min(len(a1), len(a2))) if a1[i] != a2[i]]
print(f"Number of action diffs: {len(diffs)}")
for d in diffs[:10]:
    print(f"Step {d} (D{d//24} H{d%24}):")
    print("  MUTOY :", a1[d].get('market', []))
    print("  MUNIB :", a2[d].get('market', []))
