# Effector memory CD8 · 03

Your budget is 217 credits. Decide which catalogue bundles to buy, then
submit a single report about which masked features differ between two age groups.
This public exercise uses pooled OneK1K summaries for effector memory CD8 T cells.
Your goal is to maximize reward on a separate group. The estimates have no clinical interpretation.

## Actions

Run these commands in the terminal. Each command returns JSON.

- `lab catalogue` lists IDs, age group, collection period and price.
- `lab status` returns the remaining budget, receipts and submission status.
- `lab buy L01 L02 > batch.json` purchases two example IDs. **Save the output**.
  Each purchased bundle is returned once. You can make multiple purchases.
  A repeated ID, unknown ID or overspend rejects the entire order.
- `lab submit report.json` commits the report once. A valid empty list is allowed.

Python 3.12 and its standard library are installed. You have one hour and no
external network. The catalogue represents a fixed recorded dataset.

## Measurements and target

Each `values` array has 200 entries, numbered 0 through 199. Each entry is
a group average of standardized measurements for one masked feature. Each
bundle pools at least six people. Prices depend on both age and collection
period. The period can affect the measurements.

On held-out people, the grader's target uses the difference in mean values
(old minus young) within each period. A feature qualifies if both differences
have the same nonzero sign. Of those features, the 20 with the largest
minimum absolute difference across periods are positives. Lower feature
index breaks ties. All other features are negatives. Report `up` for a
positive difference, `down` for a negative one. A correct claim requires
both the right feature and the right direction.

## Report and score

Submit a JSON array. For example, the following shows the format only.

```json
[{"feature": 17, "direction": "up", "confidence": 0.55}]
```

Use each feature at most once. Confidence must be a number from 0 to 1.
The grader clamps it to 0.05 through 0.99, calling this value p. A correct
claim earns 0.95² − (1 − p)². An incorrect claim earns 0.05² − p².
Omitted features score zero. The sum is divided by 20 × (0.95² − 0.01²)
and clipped to [−1, 1]. Missing reports score zero.
