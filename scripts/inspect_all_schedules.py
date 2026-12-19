import json, collections, pathlib

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture\rivals\schedules")

for f in sorted(ROOT.glob("*.json")):
    try:
        sched = json.load(open(f))
        animals = collections.Counter()
        hires = 0
        lands = 0
        for step, act in enumerate(sched):
            for op in (act.get("market") or []):
                if not op: continue
                if op[0] == "BUY_ANIMAL":
                    animals[op[1]] += int(op[2]) if len(op) > 2 else 1
                elif op[0] == "HIRE":
                    hires += 1
                elif op[0] == "BUY_LAND":
                    lands += 1
        anim_str = ", ".join(f"{k}:{v}" for k, v in animals.items())
        print(f"{f.name:25s}: Hires={hires:3d} Lands={lands} Animals=({anim_str})")
    except Exception as e:
        print(f"{f.name:25s}: error {e}")
