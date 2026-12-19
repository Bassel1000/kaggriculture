import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
        if hasattr(mod, attr):
            return getattr(mod, attr), mod
    raise ValueError(f"No agent in {path}")

ag_v60, mod = load(ROOT / "build" / "main.py", "v60")

print("Keys in _MOON.__dict__ (excluding builtins):")
for k in list(mod._MOON.__dict__.keys()):
    if not k.startswith("__"):
        val = mod._MOON.__dict__[k]
        print(f"  {k}: {type(val)}")
