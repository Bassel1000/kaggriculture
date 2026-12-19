import json

data = json.load(open('rivals/replays/v63/episode-106195206-replay.json', encoding='utf-8'))
steps = data['steps']

print(f"{'Step':<5} | {'Shed Wheat':<11} | {'Shed Milk':<11} | {'Milk Px':<9} | {'Wheat Px':<9} | {'Money':<8}")
print('-' * 65)

for s in range(200, 715, 24):
    obs = steps[s][1].get('observation', {})
    priv = obs.get('private', {})
    shed = priv.get('shed', {})
    px = obs.get('market', {}).get('prices', {})
    money = obs.get('farms', [{}, {}])[1].get('money', 0)
    w_shed = shed.get('WHEAT', 0)
    m_shed = shed.get('MILK', 0)
    m_px = float(px.get('MILK', 0))
    w_px = float(px.get('WHEAT', 0))
    print(f"{s:<5} | {w_shed:<11} | {m_shed:<11} | ${m_px:<8.1f} | ${w_px:<8.1f} | ${money:<8,.0f}")
