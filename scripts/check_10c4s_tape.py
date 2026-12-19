import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

mod = load(ROOT / "rivals" / "decoded_payloads" / "moon.py", "moon")

for s in range(210, 218):
    act = mod._ACTIONS_10C4S_3Q[s]
    print(f"Step {s} 10c4s_3q action:")
    print("  farmer:", act.get("farmer"))
    print("  market:", act.get("market"))
