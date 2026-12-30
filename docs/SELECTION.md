# Choosing the 32 cases

We wanted a small set where a team could see whether an agent budgets for coverage, reacts to pricing and knows when its evidence is weak. Every case is a separate, runnable instance of the same OneK1K decision problem.

## How we selected the cases

1. We considered 183 archived candidates. We excluded the reserved training and evaluation cases. We used only each candidate's purchasing data to build the public exercise, including its new scoring group. The three existing public cases kept their inputs and scoring targets.
2. We ran two fixed rules with 32 shared tie orders per candidate, using seeds 0 through 31. We required a positive balanced mean, a balanced advantage of at least 0.02 and at least three correct claims out of ten for the default balanced reference. That left 81 candidates from 40 source questions. The default reference requirement makes it easier to check a working installation.
3. We selected 32 cases by maximizing the sum of each case's mean advantage plus 1.25 times its sample standard deviation under balanced purchasing. The weight is a curation choice. We retained the three originals. We allowed one case per source question, at most two per population and source split, and one per combination of population, prices, discount period and budget. We required two to seven per population, three to twelve per price schedule and five to twelve with the older group discounted late.
4. We froze the list and repeated the comparison with seeds 1000 through 1031. We kept the full set, including the reversal and the cases where abstaining beats the balanced rule on average. All reported paired results use these second tie orders. The default reference uses sorted bundle IDs.

The [catalogue](CATALOG.md) covers seven populations, five price schedules and 21 population and source split combinations. Feature indices are local. Different questions can share people, measurements and structure. The cases are related, and the screen favors strategies similar to the balanced rule. The second round changes purchase order only. It reuses the cases, scoring groups and rules. Its results cannot establish performance on new data, training gains or differences among language models.

## What varies in a pair

Both rules can see age group, period and price before buying. They spend until nothing fits. Balanced picks the least represented affordable age and period combination first, then the lower price. Price first reverses those priorities. Both break remaining ties with the same shuffled order.

Each rule ranks features by the absolute difference between older and younger means. It compares groups within periods when possible and averages the available paired differences equally. Without overlap it uses the pooled difference, which can conflate age and period. Both submit ten signed claims at 40% confidence. We score the identical claims again at 80% to isolate the effect of confidence. The extra scores use the same purchases.

## How to interpret a result

| Question | What to inspect |
| --- | --- |
| Can buying different evidence move reward? | The mean reward difference and matched wins, ties and losses. For a clean demonstration try Central memory CD4 02. Each policy produced 32 distinct purchase sets. |
| Could the same decision rule look strong or weak in a single run? | The balanced minimum, maximum and sample SD. Price Shock spans −0.0485 to +0.3006. |
| Is the agent making too many confident claims? | Compare the same claims at 40% and 80%. Across 1,024 balanced purchases, mean reward fell from +0.0946 to +0.0365 and negative scores rose from 145 to 465. Five cases improved on average. |
| Can a trivial policy win? | Abstaining earns zero. In Regulatory 01 the balanced mean was −0.0109, even though it beat price first in 22 of 32 pairs. In Naive CD8 02 price first led by 0.0036. |
| Do the 32 orders buy 32 different sets? | All balanced cases did. Price first bought the same set every time in six cases, including Naive CD4 01. Its large gap is useful for a demo. Count distinct receipts before interpreting repeatability. |

[Per-case statistics](scores.csv) include sample standard deviations, unique receipt counts, paired win counts and both confidence levels. [Per-pair results](pairs.csv) include the seed, sorted bundle IDs, number of correct claims and rewards. The gap is a signed difference in reward units on [−1, 1]. It is not a percentage or pass rate. CSV values are rounded to six decimals after aggregation.

## Reproduce a pair

Run the following from the repository root.

```bash
python3 compare.py --verify
python3 play.py price-shock --pair 3
python3 play.py price-shock --pair 25
python3 play.py price-shock --pair 25 --confidence 80
```

Pair 1 corresponds to seed 1000. The downloadable game provides the same ordering. All cases and practice labels are public, so a blind model evaluation needs separate unseen cases. For a live pilot, record budget left, groups covered, claims submitted, accuracy, confidence, reward and whether the agent submitted at all. A valid empty report and a missed submission both earn zero, and the receipt distinguishes them.
