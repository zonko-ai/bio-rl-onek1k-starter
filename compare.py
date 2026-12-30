"""Replay matched purchases with new tie orders and export the result by case."""

import argparse
import csv
import io
from statistics import mean, stdev

from play import CASES, DATA, SEEDS, Market, grade, load, order, suggest, tie_order

SCORES = DATA.parent / "docs/scores.csv"


PAIRS = DATA.parent / "docs/pairs.csv"


def run_pair(store, targets, seed):
    catalogue = Market(store).catalogue()
    keys = tie_order(catalogue, seed)
    row = dict(case=store["case"], seed=seed)
    for name, cheap in (("balanced", False), ("price_first", True)):
        ids = order(catalogue, store["budget"], cheapest=cheap, tie_order=keys)
        lab = Market(store)
        lab.submit(suggest(lab.buy(ids)))
        score = grade(lab.report, targets)
        row[name] = score["reward"]
        row[name + "_held"] = score["held"]
        row[name + "_set"] = " ".join(sorted(ids))
        # Re-score the exact same claims to isolate confidence, without a new purchase.
        confident = [claim | {"confidence": 0.8} for claim in lab.report]
        row[name + "_at_80"] = grade(confident, targets)["reward"]
    return row


def measure(store, targets, seeds=SEEDS, *, pairs=None):
    trials = [run_pair(store, targets, seed) for seed in seeds]
    if pairs is not None:
        pairs.extend(trials)
    a = [r["balanced"] for r in trials]
    b = [r["price_first"] for r in trials]
    wins = sum(x > y for x, y in zip(a, b))
    ties = sum(x == y for x, y in zip(a, b))
    return dict(
        case=store["case"],
        pairs=len(a),
        balanced_mean=mean(a),
        price_first_mean=mean(b),
        gap=mean(a) - mean(b),
        balanced_sd=stdev(a),
        price_first_sd=stdev(b),
        balanced_min=min(a),
        balanced_max=max(a),
        wins=wins,
        ties=ties,
        losses=len(a) - wins - ties,
        balanced_sets=len({r["balanced_set"] for r in trials}),
        price_first_sets=len({r["price_first_set"] for r in trials}),
        balanced_at_80_mean=mean(r["balanced_at_80"] for r in trials),
        price_first_at_80_mean=mean(r["price_first_at_80"] for r in trials),
    )


def results(cases=CASES, pairs=None):
    for case in cases:
        yield measure(
            load(DATA / case / "store.json"),
            load(DATA / case / "labels.json"),
            pairs=pairs,
        )


def export(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(
            {k: f"{v:.6f}" if isinstance(v, float) else v for k, v in row.items()}
        )
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--case", choices=CASES)
    group.add_argument(
        "--write",
        action="store_true",
        help="Regenerate docs/scores.csv and docs/pairs.csv",
    )
    group.add_argument("--verify", action="store_true", help="Check the published CSV")
    args = parser.parse_args()
    pairs = []
    rows = list(results([args.case] if args.case else CASES, pairs))
    if args.write:
        SCORES.write_text(export(rows))
        PAIRS.write_text(export(pairs))
    elif args.verify:
        if export(rows) != SCORES.read_text() or export(pairs) != PAIRS.read_text():
            raise SystemExit("Published scores differ from these replays.")
        print(f"Reproduced {len(rows)} cases and {len(pairs)} pairs.")
    else:
        print(
            "case                  balanced ± SD   price-first ± SD      gap    W/T/L"
        )
        for r in rows:
            print(
                f"{r['case']:20} {r['balanced_mean']:+.4f} ± {r['balanced_sd']:.4f}  "
                f"{r['price_first_mean']:+.4f} ± {r['price_first_sd']:.4f}  {r['gap']:+.4f}  "
                f"{r['wins']}/{r['ties']}/{r['losses']}"
            )
