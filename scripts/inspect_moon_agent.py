import importlib.util, pathlib, inspect

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

mod = load(ROOT / "build" / "main.py", "v60")

print("inspecting _MOON._race_state:")
print(inspect.getsource(mod._MOON._race_state))

print("\ninspecting _MOON.agent:")
print(inspect.getsource(mod._MOON.agent))
