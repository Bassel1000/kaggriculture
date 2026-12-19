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

import kaggle_environments

cfg = {"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}
env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=True)
env.run([ag_v60, ag_v60])

for t in range(288, 296):
    st = env.steps[t]
    print(f"\n=================== Step {t} (Day {t//24}, Hour {t%24}) ===================")
    print("P0 action:", st[0].action)
    print("P1 action:", st[1].action)
    for pi in (0, 1):
        obs = st[pi].observation
        p_farm = obs["farms"][pi]
        p_priv = obs["private"]
        shed = p_priv.get("shed", {})
        invs = p_priv.get("inventories", [])
        wool_inv = [inv.get("WOOL", 0) for inv in invs]
        print(f"P{pi}: money={p_farm['money']}, shed_wool={shed.get('WOOL', 0)}, inv_wool={wool_inv}")
        for r_idx, row in enumerate(p_farm.get("tiles", [])):
            for c_idx, cell in enumerate(row):
                if isinstance(cell, dict) and cell.get("animal") == "SHEEP":
                    print(f"  P{pi} SHEEP ({c_idx},{r_idx}): yield={cell.get('yield_units')}, care={cell.get('care_bonus_units')}, fed={cell.get('fed_today')}, cared={cell.get('cared_today')}")
