import importlib.util, copy

spec = importlib.util.spec_from_file_location("boatlee_orig", "rivals/boatlee/boatlee_v21_decoded.py")
b_orig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b_orig)

print("Loaded boatlee_orig successfully.")
