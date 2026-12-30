# What the public game measures

## Scope

We built 32 practice environments from the observations available to buy in archived OneK1K tasks. They cover naive CD4 and CD8, central memory CD4 and CD8, effector memory CD8, gamma-delta and regulatory T cells. The budgets and relative price differences follow the source designs. Each game uses its own order for 200 masked features. A feature number has meaning only within its case. See the [catalogue](CATALOG.md) for each case and the [selection note](SELECTION.md) for overlap.

We split these observations again to create the public shopping and scoring groups. The original evaluation's held-out observations and answers are outside this release. The browser, Python and Harbor versions use the same fixed public inputs. They cannot reproduce the original study scores.

## What is in a bundle?

1. The input is an existing public OneK1K dataset. We use two age groups and two processing periods. Each cell population has its own period boundary.
2. For each masked feature, we summarized counts per person on a log2 scale after dividing by the total count, multiplying by one million and adding one. We shuffled feature indices and people within each age and period group. Roughly 40% of each group was reserved for scoring, with at least six people per group.
3. We standardized each feature using only the shopping side, with a minimum scale of 0.01. We partitioned that side into disjoint bundles of at least six people within the same age group and period. Each released value is a bundle average rounded to two decimals. The catalogue reports age group, period and the price of the **bundle**. The price does not depend on its precise size.
4. The scoring side supplied four rounded group means per feature, one for each age and period combination. Only the resulting feature labels are included for grading. Group means on the scoring side are excluded.

The public data are frozen inputs. The build scripts repackage those inputs. They do not recreate them from individual records. People can contribute to more than one case. Treat the 32 games as related examples.

## Grading

For each feature the scoring rule compares older and younger groups separately within each period. The two differences must have the same nonzero sign. Among eligible features, the 20 largest values of the weaker absolute difference qualify. Lower indices break ties. A claim holds if its feature qualifies and its direction is correct. These are game targets, with no causal or clinical interpretation.

An example report looks like this.

```json
[{"feature": 17, "direction": "down", "confidence": 0.35}]
```

Each feature index from 0 through 199 may appear once. Confidence ranges from zero to one. The scorer clamps it to 0.05 through 0.99. At the clamped value p, a correct prediction earns 0.95² − (1 − p)², a miss earns 0.05² − p² and an omitted feature earns zero. The sum is normalized by 20 × (0.95² − 0.01²) and clipped to [−1, 1]. No report and an empty report both earn zero.

## Fair use of the exercise

The public labels make local scoring possible. In Harbor the agent image receives only a command client and the lab returns purchased summaries. Keep the host checkout, browser game, other cases and verifier files outside the agent workspace. Since the public cases can be memorized, reserve new material for testing generalization.

[Data attribution and terms](../NOTICE.md)
