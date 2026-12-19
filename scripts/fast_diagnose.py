import importlib.util, pathlib, json, sys, os, glob, shutil, tarfile, hashlib
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def _find_and_add_kaggle_env():
    if "kaggle_environments" in sys.modules:
        return
    for root in [
        r"C:\Users\basse\AppData\Local\Programs\Python",
        r"C:\Users\basse\miniconda3",
        r"C:\Users\basse\anaconda3",
        r"C:\ProgramData\miniconda3",
        r"C:\ProgramData\anaconda3",
        r"C:\Users\basse\.conda",
        r"d:\Kaggle",
    ]:
        if os.path.exists(root):
            for sp in glob.glob(os.path.join(root, "**", "site-packages"), recursive=True):
                if os.path.exists(os.path.join(sp, "kaggle_environments")):
                    if sp not in sys.path:
                        sys.path.insert(0, sp)
                    return

_find_and_add_kaggle_env()

def run_game(args):
    opp_name, path_opp, seed, swap = args
    _find_and_add_kaggle_env()
    import kaggle_environments

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in ["kaggle_submission_agent", "_kaggle_submission_entrypoint", "c94_submission_agent", "agent"]:
            if hasattr(mod, attr):
                return getattr(mod, attr)
        raise ValueError(f"No agent in {path}")

    ag_v60 = load(ROOT / "build" / "main.py", "v60")
    ag_opp = load(path_opp, opp_name)

    cfg = {"episodeSteps": 720, "seed": seed, "townCenterSellInterval": 24, "townShopSellInterval": 4}
    env = kaggle_environments.make("kaggriculture", configuration=cfg, debug=False)

    p0 = ag_opp if swap else ag_v60
    p1 = ag_v60 if swap else ag_opp

    env.run([p0, p1])

    r0 = env.steps[-1][0].reward or 0
    r1 = env.steps[-1][1].reward or 0

    r_v60 = r1 if swap else r0
    r_opp = r0 if swap else r1
    seat_v60 = 1 if swap else 0
    delta = r_v60 - r_opp
    return opp_name, seed, seat_v60, r_v60, r_opp, delta

if __name__ == "__main__":
    shutil.copyfile(ROOT / "build" / "main.py", ROOT / "build" / "main_v60.py")
    with tarfile.open(ROOT / "build" / "submission_v60.tar.gz", "w:gz") as tar:
        tar.add(ROOT / "build" / "main.py", arcname="main.py")
    sz = os.path.getsize(ROOT / "build" / "submission_v60.tar.gz")
    sha = hashlib.sha256(open(ROOT / "build" / "submission_v60.tar.gz", "rb").read()).hexdigest()[:16]
    print(f"Packaged submission_v60.tar.gz ({sz:,} bytes, sha256={sha})", flush=True)

    opponents = {
        "boatlee": ROOT / "rivals" / "boatlee" / "boatlee_v21_decoded.py",
        "v59": ROOT / "build" / "main_v59.py",
        "v58": ROOT / "build" / "main_v58.py",
    }

    tasks = []
    for opp_name, path_opp in opponents.items():
        for seed in range(4):
            for swap in (False, True):
                tasks.append((opp_name, path_opp, seed, swap))

    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_game, tasks))

    results.sort(key=lambda x: (x[0], x[1], x[2]))
    print(f"{'Opponent':10s} | {'Seed':4s} | {'Seat':4s} | {'v60':10s} | {'Opp':10s} | {'Delta':8s} | Result")
    print("-" * 65)
    for opp_name, seed, seat_v60, r_v60, r_opp, delta in results:
        res = "WIN" if delta > 0 else ("TIE" if delta == 0 else "LOSS")
        print(f"{opp_name:10s} | {seed:<4d} | {seat_v60:<4d} | {r_v60:10,.0f} | {r_opp:10,.0f} | {delta:+8,.0f} | {res}")
