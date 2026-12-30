"""Illustrative deterministic policy. Operates solely on public metadata and purchases."""

from collections import Counter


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

    def averages(age, period):
        data = [
            r["values"]
            for r in rows.values()
            if r["age"] == age and (period is None or r["period"] == period)
        ]
        return [sum(column) / len(data) for column in zip(*data)]

    signal = [0.0] * 200
    for p in periods or [None]:
        old, young = averages("old", p), averages("young", p)
        signal = [s + (x - y) for s, x, y in zip(signal, old, young)]
    # Ignore floating-point noise when breaking ties between rounded measurements.
    return [
        dict(
            feature=i,
            direction="up" if signal[i] > 0 else "down",
            confidence=confidence,
        )
        for i in sorted(range(200), key=lambda i: -round(abs(signal[i]), 10))[:count]
    ]
