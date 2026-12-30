"""Compare two purchasing rules with identical report settings and paired tie orders."""

from random import Random
from statistics import mean, stdev

from play import CASES, DATA, Market, grade, load, order, suggest


def trial(case, seed, cheap):
    lab = Market(load(DATA / case / "store.json"))
    catalogue = lab.catalogue()
    keys = sorted(catalogue)
    Random(seed).shuffle(keys)
    rows = lab.buy(order(catalogue, lab.remaining, cheapest=cheap, tie_order=keys))
    lab.submit(suggest(rows))
    return grade(lab.report, load(DATA / case / "labels.json"))["reward"]


if __name__ == "__main__":
    print(
        "case           balanced mean ± SD    price-first mean ± SD   wins/ties/losses"
    )
    for case in CASES:
        a, b = [[trial(case, i, flag) for i in range(32)] for flag in (False, True)]
        wins = sum(x > y for x, y in zip(a, b))
        ties = sum(x == y for x, y in zip(a, b))
        print(
            f"{case:14} {mean(a):+.4f} ± {stdev(a):.4f}       "
            f"{mean(b):+.4f} ± {stdev(b):.4f}           {wins}/{ties}/{32 - wins - ties}"
        )
