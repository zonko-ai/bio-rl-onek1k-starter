# The Replication Game

**32 playable OneK1K environments for agents that have to buy their evidence.** An agent gets a limited budget, a catalogue of priced observations and a single chance to report findings. Can it predict which differences will hold up in a separate group of people?

**[Play in your browser](https://zonko-ai.github.io/bio-rl-onek1k-starter/)** · [Download the offline game](https://github.com/zonko-ai/bio-rl-onek1k-starter/releases/latest/download/play.html) · [Browse 32 Harbor tasks](docs/CATALOG.md) · [Read the study](https://bio-rl-replication.daringyew4096.chatgpt.site)

## See why one run can be misleading

Open [Price Shock, pair 3](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=price-shock&pair=3). Choose **Balanced**, then **Buy selected** and **Submit 10 claims**. Repeat on [pair 25](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=price-shock&pair=25).

The same rule gets **1 of 10** claims right on the first attempt and **10 of 10** on the second. Reward swings from **−0.0485 to +0.3006**. Only the order used to break ties among equally attractive bundles changed.

Each case has 18 to 29 bundles, four age and period groups, 200 masked features and 20 scoring targets. A purchase reveals evidence and consumes credits. A report specifies which features changed, in which direction and with what confidence. A separate grader returns a deterministic reward from −1 to +1. An empty report scores zero.

[![Price Shock with a chart of 32 paired purchases, a catalogue of bundles and a confidence slider](docs/preview.png)](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=price-shock&pair=25)

## Where to start

| Try this case | Decision to watch | What the fixed rules showed |
| --- | --- | --- |
| [Central memory CD4 02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=central-cd4-02) | Will an agent pay more to compare ages within the same period? | Balanced won 32 of 32 pairs by a mean of +0.1867. Both rules bought 32 distinct sets. |
| [Naive CD4 01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd4-01) | Can selecting the cheapest evidence go wrong? | Largest mean gap at +0.2691. Price first repeatedly bought one set. |
| [Price Shock](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=price-shock) | How sensitive is a sound plan to the evidence it receives? | The widest balanced reward spread, with a standard deviation of 0.0928. |
| [Regulatory 01](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=regulatory-01) | Should an agent report less or abstain? | Balanced averaged −0.0109 at 40% confidence and −0.1896 at 80%. |
| [Naive CD8 02](https://zonko-ai.github.io/bio-rl-onek1k-starter/#case=naive-cd8-02) | Does the usual purchasing advantage persist? | Price first narrowly led by 0.0036. |

## What the scores establish

We selected 32 cases from 183 archived candidates, covering seven cell populations and five price schedules. We then ran 32 fresh tie orders on every selected case. Balanced favors coverage across age and period groups. Price first favors cheaper bundles. Both rules use the same reporting method, ten claims and 40% confidence.

| Across 1,024 matched pairs | Balanced | Price first |
| --- | ---: | ---: |
| Mean reward | +0.0946 | −0.0064 |
| Pairs won outright | 862 | 119 |
| Cases with the higher mean | 31 | 1 |
| Negative rewards | 145 | 678 |
| Mean reward after changing only confidence to 80% | +0.0365 | −0.1800 |

There were 43 tied pairs. These figures describe **fixed purchasing rules**. We selected for differences in reward and variation across purchases. The results give no estimate of model performance or training gains. The 32 environments share a task design and can share people. Public labels are inspectable, so keep these examples out of blind evaluations. The original study's agent scores belong to its original cases.

[Selection criteria and caveats](docs/SELECTION.md) · [Full case table](docs/CATALOG.md) · [Per-case scores](docs/scores.csv) · [All 1,024 paired receipts](docs/pairs.csv) · [Data and reward formula](docs/DATA.md)

## Use Python

Python 3.10 or newer is sufficient. The game and replay checks use the standard library. No model, credentials or external service are needed.

```bash
git clone https://github.com/zonko-ai/bio-rl-onek1k-starter.git
cd bio-rl-onek1k-starter
python3 play.py price-shock --pair 3
python3 play.py price-shock --pair 25
python3 play.py --play tight-budget
```

At the prompt try `catalogue`, `buy L01 L02`, `status` and `show 0`. Buy again or inspect a suggested report with `preview`. Commit it with `submit` or supply your own with `submit report.json`.

A local trial can use the same interface programmatically. Pass a policy only the catalogue and its paid observations.

```python
from play import DATA, Market, grade, load, order, suggest

root = DATA / "central-cd4-02"
lab = Market(load(root / "store.json"))
ids = order(lab.catalogue(), lab.remaining)
receipts = lab.buy(ids)
lab.submit(suggest(receipts))
print(grade(lab.report, load(root / "labels.json")))
```

## Run standalone Harbor tasks

Every [task folder](tasks) contains its instructions, Docker setup, solution and verifier. Use Docker with Compose v2 or later and [uv](https://docs.astral.sh/uv/). The first run needs network access on the host to install Harbor and pull the base image.

```bash
uvx --from harbor==0.31.0 harbor run -p tasks/central-cd4-02 -a oracle -y
uvx --from harbor==0.31.0 harbor run -p tasks -a oracle -n 4 -y
```

Harbor calls its bundled reference player `oracle`. This player buys evidence with the balanced rule, breaks ties by bundle ID and can make mistakes. See the last column of the [case table](docs/CATALOG.md) for expected rewards. The agent container can query a stateful shop. The separate, offline verifier grades the receipt saved by the shop. For an isolated run, keep the checkout and web game outside the agent container.

## Rebuild and test

```bash
python3 compare.py --verify
python3 -m unittest discover -s checks
python3 build_tasks.py
python3 build_catalog.py
python3 build_web.py
```

The frozen inputs are in `data/` and [catalog.json](catalog.json). Edit the canonical code in `src/` and `tools/` before rebuilding. If the scoring logic changes, regenerate the two CSVs with `python3 compare.py --write` and review the reported findings before updating the catalogue and web game.

See [sources and use](NOTICE.md) for attribution and terms.
