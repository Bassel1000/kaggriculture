"""Forced-fire verification for v87.

The bench shows v87 is DORMANT vs v86 (1-1-14, $0) because v86 never gets 2+
animals ahead of itself -- the v83/v85 dormant precedent. Dormant is safe but
proves nothing, so this harness manufactures the board the forensics actually
found (EP 114825517: opponent at 23 animals / 24 pastures, us at 15 with 10
stuck in the shed).

Two independent checks:

  `--mode expander`  a v86-DERIVED rival (so it keeps real crop income and is a
                     competent opponent) with a free-pasture + animal-racing
                     overlay bolted on -- the Atakan archetype. Confirms the
                     diff>=2 gate actually opens and measures the cash effect.

  `--mode force`     the same board but with v87's own _V87_DIFF forced to -99
                     so the ramp is always on. Isolates the ramp's value from
                     "does the gate ever open" -- a direct ablation of the
                     pasture build against an identical v86 baseline.

Measured: pasture count, herd, stranded animals (UNSELLABLE per
kaggriculture.py:596, so a stranded animal is money with no recovery), cash.

Usage:
  python scripts/verify_v87_fire.py --mode expander --agent v86 --seeds 3
  python scripts/verify_v87_fire.py --mode expander --agent v87 --seeds 3
  python scripts/verify_v87_fire.py --mode force    --agent v87 --seeds 3
"""
import argparse
import importlib.util
import json
import pathlib

import kaggle_environments

ROOT = pathlib.Path(r"D:\Kaggle\Kaggriculture")
ANIMALS = ("COW", "SHEEP", "GOOSE")
ANIMAL_COST = {"COW": 400, "SHEEP": 500, "GOOSE": 300}


def load(which):
    path = ROOT / "build" / ("main_%s.py" % which)
    spec = importlib.util.spec_from_file_location(which, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def count_animals(farm, animal):
    return sum(1 for r in (farm.get("tiles") or [])
               for x in r if isinstance(x, dict) and x.get("animal") == animal)


def count_pastures(farm):
    return sum(1 for r in (farm.get("tiles") or [])
               for x in r if isinstance(x, dict) and x.get("kind") == "PASTURE")


def make_expander(base_agent, target=26):
    """v86's own engine (real income) + free-pasture build + animal racing."""
    def ag(obs, config=None):
        try:
            action = base_agent(obs, config)
        except Exception:
            action = {"farmer": ["PASS"], "hands": [], "market": []}
        try:
            if not isinstance(action, dict):
                return action
            if int(obs.get("step", 0) or 0) > 600:
                return action
            seat = int(obs.get("player", 0) or 0)
            farms = obs.get("farms") or []
            my = farms[seat] if seat < len(farms) else {}
            opp = farms[1 - seat] if (1 - seat) < len(farms) else {}
            shed = {k: int(v or 0) for k, v in
                    ((obs.get("private") or {}).get("shed") or {}).items()}
            money = float(my.get("money", 0) or 0)
            tiles = my.get("tiles") or []
            mine = sum(count_animals(my, a) for a in ANIMALS)
            theirs = sum(count_animals(opp, a) for a in ANIMALS)
            px = (obs.get("market") or {}).get("prices") or {}

            market = list(action.get("market") or [])
            animal = "SHEEP" if float(px.get("WOOL", 0) or 0) >= 150 else "COW"
            price = ANIMAL_COST[animal]
            # race: only buy while we are at or behind the rival
            if (mine < target and mine <= theirs and money >= price + 300
                    and shed.get(animal, 0) < 3 and len(market) < 10):
                market.append(["BUY_ANIMAL", animal, 1])
            action["market"] = market

            units = [list(my.get("farmer") or [4, 4])] + [
                list(h) for h in (my.get("hands") or [])]
            hands = action.get("hands")
            if not isinstance(hands, list) or len(units) < 2:
                return action
            while len(hands) < len(units) - 1:
                hands.append(["PASS"])

            # Place ANY waiting animal when standing on a free pasture --
            # not just the species we prefer to buy, or the rival hoards them.
            for i, pos in enumerate(units[1:]):
                if i >= len(hands):
                    continue
                waiting = [a for a in ANIMALS if shed.get(a, 0) > 0]
                if not waiting:
                    break
                x, y = pos[0], pos[1]
                t = tiles[y][x] if (0 <= y < len(tiles)
                                    and 0 <= x < len(tiles[y])) else None
                if isinstance(t, dict) and t.get("kind") == "PASTURE" \
                        and not t.get("animal"):
                    hands[i] = ["PLACE", waiting[0], 1]
                    shed[waiting[0]] -= 1

            bare = [(y, x) for y, r in enumerate(tiles) for x, t in enumerate(r)
                    if t is None]
            built = 0
            for i, pos in enumerate(units[1:]):
                if built >= 2 or not bare or i >= len(hands):
                    break
                if not isinstance(hands[i], list) or not hands[i] \
                        or hands[i][0] != "PASS":
                    continue
                ty, tx = bare[0]
                if pos[0] == tx and pos[1] == ty:
                    hands[i] = ["BUILD_PASTURE"]
                    bare.pop(0)
                else:
                    dy = ty - pos[1]
                    dx = tx - pos[0]
                    hands[i] = (["SOUTH" if dy > 0 else "NORTH"] if dy
                                else ["EAST" if dx > 0 else "WEST"])
                built += 1
            return action
        except Exception:
            return action
    return ag


def measure(which, seeds, mode, target):
    mod = load(which)
    if mode == "force":
        mod._V87_DIFF = -99          # ablation: ramp always on
    expander = make_expander(load("v86").agent, target=target)
    agent = mod.agent
    rows = []
    for seed in range(seeds):
        for swap in (False, True):
            cfg = {"episodeSteps": 720, "seed": seed,
                   "townCenterSellInterval": 24, "townShopSellInterval": 4}
            env = kaggle_environments.make("kaggriculture", configuration=cfg,
                                           debug=False)
            if swap:
                env.run([expander, agent])
                si = 1
            else:
                env.run([agent, expander])
                si = 0
            obs = env.steps[-1][si].observation
            seat = int(obs.get("player", 0) or 0)
            farms = obs.get("farms") or []
            my = farms[seat] if seat < len(farms) else {}
            opp = farms[1 - seat] if (1 - seat) < len(farms) else {}
            shed = {k: int(v or 0) for k, v in
                    ((obs.get("private") or {}).get("shed") or {}).items()}
            stranded = {a: shed.get(a, 0) for a in ANIMALS if shed.get(a, 0)}
            r = {"seed": seed, "swap": swap,
                 "money": float(my.get("money", 0) or 0),
                 "opp_money": float(opp.get("money", 0) or 0),
                 "herd": sum(count_animals(my, a) for a in ANIMALS),
                 "opp_herd": sum(count_animals(opp, a) for a in ANIMALS),
                 "pasture": count_pastures(my), "opp_pasture": count_pastures(opp),
                 "stranded": stranded,
                 "stranded_usd": sum(shed.get(a, 0) * ANIMAL_COST[a]
                                     for a in ANIMALS)}
            rows.append(r)
            print("  {} seed{}{}: ${:,.0f} vs ${:,.0f} | herd {}/{} | pasture "
                  "{}/{} | stranded {}".format(
                      which, seed, " (S1)" if swap else " (S0)", r["money"],
                      r["opp_money"], r["herd"], r["opp_herd"], r["pasture"],
                      r["opp_pasture"], stranded or "-"), flush=True)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent", default="v87", choices=["v86", "v87"])
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--target", type=int, default=26)
    ap.add_argument("--mode", default="expander", choices=["expander", "force"])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    print("=== {} : {} vs v86-derived expander(target={}), {} seeds x2 seats ==="
          .format(a.mode, a.agent, a.target, a.seeds), flush=True)
    rows = measure(a.agent, a.seeds, a.mode, a.target)
    n = len(rows)

    def avg(k):
        return sum(r[k] for r in rows) / n

    print("\n--- {} / {} ---".format(a.mode, a.agent))
    print("avg money   ${:,.0f} vs opp ${:,.0f}   margin ${:+,.0f}".format(
        avg("money"), avg("opp_money"), avg("money") - avg("opp_money")))
    print("avg herd    {:.1f} vs {:.1f}".format(avg("herd"), avg("opp_herd")))
    print("avg pasture {:.1f} vs {:.1f}".format(avg("pasture"), avg("opp_pasture")))
    print("stranded animals: {} of {} games, ${:,.0f} dead".format(
        sum(1 for r in rows if r["stranded"]), n,
        sum(r["stranded_usd"] for r in rows)))
    if a.out:
        json.dump(rows, open(a.out, "w"), indent=1)
        print("wrote", a.out)


if __name__ == "__main__":
    main()
