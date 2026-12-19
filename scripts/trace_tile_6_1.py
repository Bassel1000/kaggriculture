import importlib.util, pathlib

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
        if hasattr(mod, attr):
            return getattr(mod, attr)
    raise ValueError(f"No agent in {path}")

ag_v60 = load(ROOT / "build" / "main.py", "v60")
ag_boatlee = load(ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py", "boatlee")

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)
env.run([ag_v60, ag_boatlee])

for s in range(190, 212):
    st = env.steps[s]
    t0 = st[0].observation["farms"][0]["tiles"][1][6]
    t1 = st[1].observation["farms"][1]["tiles"][1][6]
    f0 = st[0].observation["farms"][0]["farmer"]
    f1 = st[1].observation["farms"][1]["farmer"]
    a0 = st[0].action.get("farmer") if st[0].action else None
    a1 = st[1].action.get("farmer") if st[1].action else None
    print(f"Step {s}:")
    print(f"  P0 pos: {f0}, act: {a0}, tile(6,1): {t0}")
    print(f"  P1 pos: {f1}, act: {a1}, tile(6,1): {t1}")
    if t0 != t1:
        print(f"--> TILE DIVERGED AT STEP {s}!")
        break
