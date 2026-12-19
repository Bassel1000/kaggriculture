import json

d = json.load(open('actions.json'))
t = d[0]
for i in range(192, 216):
    s = t[i]
    farmer = s.get("farmer")
    hands = s.get("hands")
    print(f'plan0 s{i}: farmer={farmer} hands={hands}')
