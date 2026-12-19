import json, pathlib
lug=json.load(open(r"D:\Kaggle\Kaggriculture\rivals\lugovoy_schedule.json"))
for step in [0,1,2,24,48,72,96,120,144,168,192,216,240]:
    print(step, lug[step])
