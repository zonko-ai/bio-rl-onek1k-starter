# All 32 environments

Select a name to play online or open its Harbor folder. Rows are ranked by mean balanced reward minus mean price-first reward. SD measures how much balanced reward varies across the 32 tie orders. The last column gives the expected Harbor reference reward with the default order.

Every row uses the same 10-claim reporting rule at 40% confidence. The comparisons use fixed purchasing rules. See [selection and limitations](SELECTION.md), [case scores](scores.csv), [all paired purchases](pairs.csv) and [machine-readable settings](../catalog.json).

Prices are in credits. The discount column identifies the period when the older group costs less. Younger bundles have the opposite schedule. A shared partition identifies cases drawn from the same population and source split. People may recur across different partitions too.

| Play | Task | Partition | Budget | Prices | Discount | Balanced | Price first | Gap | SD | Harbor |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| [naive-cd4-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-01) | [Files](../tasks/naive-cd4-01) | P17 | 117 | 6 / 12 | early | +0.1818 | -0.0873 | +0.2691 | 0.0326 | +0.223016 |
| [gamma-delta-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=gamma-delta-01) | [Files](../tasks/gamma-delta-01) | P13 | 84 | 6 / 18 | early | +0.1491 | -0.0485 | +0.1976 | 0.0506 | +0.106660 |
| [central-cd4-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-02) | [Files](../tasks/central-cd4-02) | P03 | 80 | 6 / 12 | early | +0.1333 | -0.0533 | +0.1867 | 0.0467 | +0.106660 |
| [central-cd4-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-01) | [Files](../tasks/central-cd4-01) | P03 | 124 | 6 / 24 | early | +0.0982 | -0.0873 | +0.1854 | 0.0564 | +0.145445 |
| [naive-cd4-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-02) | [Files](../tasks/naive-cd4-02) | P15 | 95 | 6 / 12 | early | +0.1988 | +0.0206 | +0.1782 | 0.0378 | +0.223016 |
| [central-cd4-03](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-03) | [Files](../tasks/central-cd4-03) | P02 | 167 | 12 / 30 | early | +0.0897 | -0.0861 | +0.1757 | 0.0557 | +0.067875 |
| [effector-cd8-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-01) | [Files](../tasks/effector-cd8-01) | P10 | 93 | 6 / 18 | early | +0.0909 | -0.0642 | +0.1551 | 0.0416 | +0.145445 |
| [effector-cd8-03](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-03) | [Files](../tasks/effector-cd8-03) | P07 | 217 | 12 / 30 | early | +0.0933 | -0.0485 | +0.1418 | 0.0336 | +0.145445 |
| [effector-cd8-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-02) | [Files](../tasks/effector-cd8-02) | P07 | 112 | 6 / 24 | early | +0.1273 | -0.0097 | +0.1370 | 0.0653 | +0.223016 |
| [naive-cd4-03](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-03) | [Files](../tasks/naive-cd4-03) | P16 | 266 | 12 / 30 | early | +0.1951 | +0.0642 | +0.1309 | 0.0372 | +0.261802 |
| [effector-cd8-05](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-05) | [Files](../tasks/effector-cd8-05) | P09 | 146 | 6 / 24 | early | +0.1248 | -0.0012 | +0.1261 | 0.0462 | +0.145445 |
| [tight-budget](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=tight-budget) | [Files](../tasks/tight-budget) | P18 | 66 | 6 / 12 | early | +0.1309 | +0.0097 | +0.1212 | 0.0519 | +0.184231 |
| [central-cd4-04](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-04) | [Files](../tasks/central-cd4-04) | P04 | 144 | 6 / 30 | early | +0.1042 | -0.0109 | +0.1151 | 0.0417 | +0.106660 |
| [naive-cd4-04](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-04) | [Files](../tasks/naive-cd4-04) | P18 | 121 | 6 / 18 | early | +0.1212 | +0.0121 | +0.1091 | 0.0470 | +0.029089 |
| [effector-cd8-04](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-04) | [Files](../tasks/effector-cd8-04) | P10 | 144 | 6 / 30 | early | +0.1091 | +0.0097 | +0.0994 | 0.0703 | +0.067875 |
| [central-cd8-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd8-02) | [Files](../tasks/central-cd8-02) | P05 | 84 | 6 / 18 | early | +0.0861 | -0.0097 | +0.0958 | 0.0512 | +0.029089 |
| [central-cd8-03](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd8-03) | [Files](../tasks/central-cd8-03) | P06 | 131 | 6 / 30 | early | +0.0970 | +0.0036 | +0.0933 | 0.0327 | +0.106660 |
| [gamma-delta-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=gamma-delta-02) | [Files](../tasks/gamma-delta-02) | P11 | 103 | 6 / 18 | early | +0.0703 | -0.0182 | +0.0885 | 0.0675 | +0.067875 |
| [central-cd8-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd8-01) | [Files](../tasks/central-cd8-01) | P06 | 124 | 6 / 24 | early | +0.0558 | -0.0291 | +0.0848 | 0.0477 | +0.067875 |
| [price-shock](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=price-shock) | [Files](../tasks/price-shock) | P09 | 101 | 6 / 24 | early | +0.0630 | -0.0158 | +0.0788 | 0.0928 | +0.145445 |
| [period-check](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=period-check) | [Files](../tasks/period-check) | P02 | 117 | 6 / 12 | early | +0.0400 | -0.0364 | +0.0764 | 0.0465 | +0.029089 |
| [gamma-delta-03](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=gamma-delta-03) | [Files](../tasks/gamma-delta-03) | P12 | 95 | 6 / 12 | early | +0.1406 | +0.0703 | +0.0703 | 0.0470 | +0.145445 |
| [gamma-delta-04](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=gamma-delta-04) | [Files](../tasks/gamma-delta-04) | P12 | 101 | 6 / 24 | early | +0.0909 | +0.0206 | +0.0703 | 0.0520 | +0.029089 |
| [naive-cd4-05](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-05) | [Files](../tasks/naive-cd4-05) | P15 | 150 | 12 / 30 | early | +0.0473 | -0.0073 | +0.0545 | 0.0583 | +0.106660 |
| [effector-cd8-06](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=effector-cd8-06) | [Files](../tasks/effector-cd8-06) | P08 | 84 | 6 / 18 | late | +0.0097 | -0.0412 | +0.0509 | 0.0574 | +0.067875 |
| [regulatory-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=regulatory-01) | [Files](../tasks/regulatory-01) | P21 | 131 | 6 / 30 | early | -0.0109 | -0.0606 | +0.0497 | 0.0516 | +0.029089 |
| [central-cd4-05](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-05) | [Files](../tasks/central-cd4-05) | P04 | 95 | 6 / 12 | late | +0.1236 | +0.0921 | +0.0315 | 0.0539 | +0.145445 |
| [regulatory-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=regulatory-02) | [Files](../tasks/regulatory-02) | P20 | 146 | 6 / 24 | early | -0.0000 | -0.0218 | +0.0218 | 0.0451 | +0.029089 |
| [naive-cd8-01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd8-01) | [Files](../tasks/naive-cd8-01) | P19 | 84 | 6 / 18 | late | +0.0133 | -0.0073 | +0.0206 | 0.0309 | +0.029089 |
| [gamma-delta-05](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=gamma-delta-05) | [Files](../tasks/gamma-delta-05) | P14 | 84 | 6 / 18 | late | +0.1564 | +0.1454 | +0.0109 | 0.0698 | +0.145445 |
| [central-cd4-06](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-06) | [Files](../tasks/central-cd4-06) | P01 | 183 | 12 / 30 | late | +0.0933 | +0.0824 | +0.0109 | 0.0518 | +0.106660 |
| [naive-cd8-02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd8-02) | [Files](../tasks/naive-cd8-02) | P19 | 217 | 12 / 30 | early | +0.0036 | +0.0073 | -0.0036 | 0.0389 | +0.029089 |
