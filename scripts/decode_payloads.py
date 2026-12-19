import importlib.util, pathlib, zlib, base64

ROOT = pathlib.Path(r"d:\Kaggle\Kaggriculture")

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

mod = load(ROOT / "build" / "main.py", "v60")

out_dir = ROOT / "rivals" / "decoded_payloads"
out_dir.mkdir(parents=True, exist_ok=True)

for name, payload in [
    ("moon.py", mod._MOON_PAYLOAD),
    ("mutoy.py", mod._MUTOY_PAYLOAD),
    ("munib.py", mod._MUNIB_PAYLOAD),
]:
    src = zlib.decompress(base64.b85decode(payload)).decode("utf-8")
    (out_dir / name).write_text(src, encoding="utf-8")
    print(f"Wrote {name} ({len(src)} chars, {len(src.splitlines())} lines)")
