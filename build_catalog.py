"""Generate the public case index from measured rewards and the frozen catalogue."""

import csv

from compare import SCORES
from play import CATALOG, DATA, episode

website = "https://zonko-ai.github.io/bio-rl-onek1k-starter/"
docs = DATA.parent / "docs"
with SCORES.open() as f:
    scores = sorted(csv.DictReader(f), key=lambda r: -float(r["gap"]))

lines = [
    "# All 32 environments",
    "",
    "Select a name to play online or open its Harbor folder. Rows are ranked by mean balanced reward minus mean price-first reward. SD measures how much balanced reward varies across the 32 tie orders. The last column gives the expected Harbor reference reward with the default order.",
    "",
    "Every row uses the same 10-claim reporting rule at 40% confidence. The comparisons use fixed purchasing rules. See [selection and limitations](SELECTION.md), [case scores](scores.csv), [all paired purchases](pairs.csv) and [machine-readable settings](../catalog.json).",
    "",
    "Prices are in credits. The discount column identifies the period when the older group costs less. Younger bundles have the opposite schedule. A shared partition identifies cases drawn from the same population and source split. People may recur across different partitions too.",
    "",
    "| Play | Task | Partition | Budget | Prices | Discount | Balanced | Price first | Gap | SD | Harbor |",
    "| --- | --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |",
]
for row in scores:
    case = row["case"]
    meta = CATALOG[case]
    a, b = meta["prices"]
    lines.append(
        f"| [{case}]({website}#case={case}) | [Files](../tasks/{case}) | {meta['partition']} | {meta['credits']} | {a} / {b} | {meta['older_discount_period']} | {float(row['balanced_mean']):+.4f} | {float(row['price_first_mean']):+.4f} | {float(row['gap']):+.4f} | {float(row['balanced_sd']):.4f} | {episode(case)['reward']:+.6f} |"
    )
(docs / "CATALOG.md").write_text("\n".join(lines) + "\n")
