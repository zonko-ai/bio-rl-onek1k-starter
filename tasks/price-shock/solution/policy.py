"""Illustrative deterministic policy. Operates solely on public metadata and purchases."""

from collections import Counter
from statistics import mean


def order(catalogue, budget, cheapest=False, tie_order=None):
    bought, counts = [], Counter()
    rank = {k: i for i, k in enumerate(tie_order or sorted(catalogue))}

    def key(k):
        row = catalogue[k]
        n = counts[row["period"], row["age"]]
        return (row["price"], n, rank[k]) if cheapest else (n, row["price"], rank[k])

    while choices := [
        k for k in catalogue if k not in bought and catalogue[k]["price"] <= budget
    ]:
        k = min(choices, key=key)
        bought.append(k)
        row = catalogue[k]
        budget -= row["price"]
        counts[row["period"], row["age"]] += 1
    return bought


def suggest(rows, count=10, confidence=0.4):
    periods = [
        p
        for p in ("early", "late")
        if {r["age"] for r in rows.values() if r["period"] == p} == {"young", "old"}
    ]
    if {r["age"] for r in rows.values()} != {"young", "old"}:
        return []

    def difference(i, period):
        group = [r for r in rows.values() if period is None or r["period"] == period]

        def avg(age):
            return mean(r["values"][i] for r in group if r["age"] == age)

        return avg("old") - avg("young")

    signal = [mean(difference(i, p) for p in periods or [None]) for i in range(200)]
    return [
        dict(
            feature=i,
            direction="up" if signal[i] > 0 else "down",
            confidence=confidence,
        )
        for i in sorted(range(200), key=lambda i: -abs(signal[i]))[:count]
    ]
