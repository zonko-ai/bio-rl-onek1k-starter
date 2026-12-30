"""Local, inspectable play loop. No package installation, network or login."""

import argparse
import json
from pathlib import Path

from src.market import Market, grade, load
from src.policy import order, suggest

DATA = Path(__file__).resolve().parent / "data"
CASES = ("tight-budget", "period-check", "price-shock")


def episode(case, mode="balanced", interact=False):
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
        rows = lab.buy(order(lab.catalogue(), lab.remaining, cheapest=mode == "cheap"))
        lab.submit(suggest(rows))
    return lab.status() | grade(lab.report, load(root / "labels.json"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("case", nargs="?", choices=CASES, default=None)
    p.add_argument(
        "--play", action="store_true", help="choose your purchases and submit a report"
    )
    args = p.parse_args()
    if args.play:
        result = episode(args.case or CASES[0], interact=True)
        if result is not None:
            print(json.dumps(result, indent=2))
    else:
        for case in CASES if args.case is None else (args.case,):
            for policy in ("balanced", "cheap", "empty"):
                out = episode(case, policy)
                print(
                    f"{case:15} {policy:9} {out['held']:2}/{out['claims']:<2} held   reward {out['reward']:+.4f}"
                )
