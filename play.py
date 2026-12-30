"""Local, inspectable play loop. No package installation, network or login."""

import argparse
import json
from pathlib import Path
from random import Random

from src.market import Market, grade, load
from src.policy import order, suggest

DATA = Path(__file__).resolve().parent / "data"
CATALOG = {row["id"]: row for row in load(DATA.parent / "catalog.json")}
CASES = tuple(CATALOG)


SEEDS = range(1000, 1032)


def tie_order(catalogue, seed):
    keys = sorted(catalogue)
    Random(seed).shuffle(keys)
    return keys


def episode(case, mode="balanced", interact=False, pair=None, confidence=0.4):
    root = DATA / case
    lab = Market(load(root / "store.json"))
    rows = {}
    if interact:
        print(
            "catalogue | buy L01 L02 | status | show 0 | preview | submit | submit file.json | quit"
        )
        print(json.dumps(lab.status()))
        while lab.report is None:
            try:
                line = input("> ").strip().split()
                if not line:
                    continue
                cmd, *args = line
                if cmd == "quit":
                    return
                if cmd == "catalogue":
                    for k, r in lab.catalogue().items():
                        print(
                            k,
                            r["age"],
                            r["period"],
                            r["price"],
                            "*" if k in rows else "",
                        )
                elif cmd == "buy":
                    rows.update(lab.buy(args))
                    print(lab.status())
                elif cmd == "status":
                    print(lab.status())
                elif cmd == "show" and len(args) == 1 and 0 <= int(args[0]) < 200:
                    print({k: r["values"][int(args[0])] for k, r in rows.items()})
                elif cmd == "preview":
                    print(json.dumps(suggest(rows), indent=2))
                elif cmd == "submit":
                    lab.submit(load(args[0]) if args else suggest(rows))
                else:
                    print("Unknown command. Use catalogue to see available bundles.")
            except (OSError, ValueError) as e:
                print(e)
            except EOFError:
                return
    elif mode == "empty":
        lab.submit([])
    else:
        catalogue = lab.catalogue()
        if pair is not None and pair not in range(1, len(SEEDS) + 1):
            raise ValueError("Use a pair number from 1 through 32")
        keys = None if pair is None else tie_order(catalogue, SEEDS[pair - 1])
        rows = lab.buy(
            order(catalogue, lab.remaining, cheapest=mode == "cheap", tie_order=keys)
        )
        lab.submit(suggest(rows, confidence=confidence))
    return lab.status() | grade(lab.report, load(root / "labels.json"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("case", nargs="?", choices=CASES, default=None)
    p.add_argument(
        "--play", action="store_true", help="choose your purchases and submit a report"
    )
    p.add_argument(
        "--pair",
        type=int,
        choices=range(1, len(SEEDS) + 1),
        metavar="1-32",
        help="replay a paired tie order",
    )
    p.add_argument(
        "--confidence",
        type=int,
        choices=range(5, 100),
        metavar="5-99",
        help="fixed-rule confidence in percent (default 40)",
    )
    args = p.parse_args()
    if args.play and (args.pair is not None or args.confidence is not None):
        p.error("--pair and --confidence apply to fixed rules only")
    if args.play:
        result = episode(args.case or CASES[0], interact=True)
        if result is not None:
            print(json.dumps(result, indent=2))
    else:
        for case in CASES if args.case is None else (args.case,):
            for policy in ("balanced", "cheap", "empty"):
                out = episode(
                    case,
                    policy,
                    pair=args.pair,
                    confidence=(args.confidence or 40) / 100,
                )
                print(
                    f"{case:20} {policy:9} {out['held']:2}/{out['claims']:<2} held   reward {out['reward']:+.4f}"
                )
