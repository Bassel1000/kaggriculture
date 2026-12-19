import base64, zlib, re, json

code = open('rivals/boatlee/boatlee_v21_decoded.py').read()
matches = dict(re.findall(r'_([A-Z_]+)_PAYLOAD\s*=\s*"([^"]+)"', code))
src_mutoy = zlib.decompress(base64.b85decode(matches['MUTOY'])).decode('utf-8')
src_munib = zlib.decompress(base64.b85decode(matches['MUNIB'])).decode('utf-8')
print('src equal?:', src_mutoy == src_munib)

m1 = re.search(r'b85decode\("([^"]+)"\)', src_mutoy).group(1)
m2 = re.search(r'b85decode\("([^"]+)"\)', src_munib).group(1)
a1 = json.loads(zlib.decompress(base64.b85decode(m1)).decode())
a2 = json.loads(zlib.decompress(base64.b85decode(m2)).decode())
print('actions equal?:', a1 == a2)
if a1 != a2:
    diffs = [i for i in range(min(len(a1), len(a2))) if a1[i] != a2[i]]
    print(f'Number of action diffs: {len(diffs)}, first diff at step {diffs[0]}')
    print('  mutoy:', a1[diffs[0]])
    print('  munib:', a2[diffs[0]])
