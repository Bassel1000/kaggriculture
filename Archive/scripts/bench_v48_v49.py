"""Seat-debiased local benchmark: v48 (pure anchor) vs v49 (timing) vs starter."""
import importlib.util, pathlib, sys
import kaggle_environments

def load_agent(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")
v48_path = ROOT / "build" / "main_v48.py"
v49_path = ROOT / "build" / "main_v49.py"  # currently build/main.py is v49, but we have v49 file
# Ensure v48/v49 exist
import shutil
# v48 is main_v48.py, v49 is build/main.py (34421)
if not v48_path.exists():
    # fallback
    v48_path = ROOT / "build" / "main_v48_only.py"
# Load starter via kaggle env string
# For local we need pure schedule agents for comparison
def bench(a_path, b_label, episodes=4):
    a = load_agent(str(a_path), "agent_a")
    b = b_label  # "random" or "starter" string for kaggle env
    # we will run both seats
    wins_a = 0; wins_b=0; ties=0
    scores_a=[]; scores_b=[]
    for seed in range(episodes):
        for swap in (False, True):
            env = kaggle_environments.make("kaggriculture", configuration={"episodeSteps":720, "seed":seed}, debug=False)
            if b_label in ("random","starter"):
                # kaggle env accepts string
                if swap:
                    env.run([b_label, a])
                    ra = env.steps[-1][1].reward; rb = env.steps[-1][0].reward
                else:
                    env.run([a, b_label])
                    ra = env.steps[-1][0].reward; rb = env.steps[-1][1].reward
            else:
                b_agent = load_agent(str(b_label), "agent_b")
                if swap:
                    env.run([b_agent, a]); ra = env.steps[-1][1].reward; rb = env.steps[-1][0].reward
                else:
                    env.run([a, b_agent]); ra = env.steps[-1][0].reward; rb = env.steps[-1][1].reward
            scores_a.append(ra); scores_b.append(rb)
            if ra>rb: wins_a+=1
            elif rb>ra: wins_b+=1
            else: ties+=1
            print(f"seed {seed} swap={swap} A={ra:,.0f} B={rb:,.0f} diff={ra-rb:+,.0f}")
    print(f" -> A wins {wins_a} B wins {wins_b} ties {ties} | A avg {sum(scores_a)/len(scores_a):,.0f} B avg {sum(scores_b)/len(scores_b):,.0f}")
    return wins_a,wins_b,ties

print("=== v48 (pure anchor) vs starter (seat-debiased, 8 games) ===")
bench(v48_path, "starter", episodes=4)
print("\n=== v48 vs random ===")
bench(v48_path, "random", episodes=2)
print("\n=== v49 (timing) vs starter ===")
# v49 is build/main.py
v49_real = ROOT / "build" / "main.py"
bench(v49_real, "starter", episodes=4)
print("\n=== v48 vs v49 head-to-head (8 games, seat-debiased) ===")
bench(v48_path, str(v49_real), episodes=4)
