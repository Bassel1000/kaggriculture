import kaggle_environments, pathlib, importlib.util

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")
spec = importlib.util.spec_from_file_location("boatlee", str(ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ag = getattr(mod, "kaggle_submission_agent", getattr(mod, "_kaggle_submission_entrypoint", None))

env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps": 720, "seed": 0, "townCenterSellInterval": 24, "townShopSellInterval": 4}, debug=True)

env.reset()
for step in range(230):
    state = env.state
    # Check all weeds for P0 and P1
    f0_tiles = state[0].observation["farms"][0]["tiles"]
    f1_tiles = state[0].observation["farms"][1]["tiles"]
    weeds_p0 = [(x, y) for y, row in enumerate(f0_tiles) for x, t in enumerate(row) if isinstance(t, dict) and t.get("kind") == "WEED"]
    weeds_p1 = [(x, y) for y, row in enumerate(f1_tiles) for x, t in enumerate(row) if isinstance(t, dict) and t.get("kind") == "WEED"]
    
    if weeds_p0 or weeds_p1:
        if step % 24 == 0 or step in range(205, 215):
            print(f"Step {step}: P0 weeds={weeds_p0} | P1 weeds={weeds_p1}")
            
    # Also check actions at step 209-214
    act0 = ag(state[0].observation, env.configuration)
    act1 = ag(state[1].observation, env.configuration)
    if step in range(208, 215):
        f0_pos = state[0].observation["farms"][0]["farmer"]
        f1_pos = state[0].observation["farms"][1]["farmer"]
        print(f"  Step {step}: P0 farmer pos={f0_pos} act={act0.get('farmer')} | P1 farmer pos={f1_pos} act={act1.get('farmer')}")
    env.step([act0, act1])
