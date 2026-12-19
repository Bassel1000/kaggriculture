import base64, zlib, re

code = open('rivals/boatlee/boatlee_v21_decoded.py').read()
matches = re.findall(r'_([A-Z]+)_PAYLOAD\s*=\s*"([^"]+)"', code)
for name, payload in matches:
    src = zlib.decompress(base64.b85decode(payload)).decode('utf-8')
    print(f"=== {name} ===")
    if name == "MUTOY":
        idx = src.find("def _front_run(")
        if idx != -1:
            print(src[idx:idx+800])
