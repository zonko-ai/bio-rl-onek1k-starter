# The Replication Game

**Can you spend 66 credits on evidence and make claims that hold up on unseen people?** Try three OneK1K environments from Bio-RL. You choose what to buy, how many claims to make and how confident to be. A deterministic grader returns a reward between −1 and +1.

[Download the offline game](https://github.com/zonko-ai/bio-rl-onek1k-starter/releases/latest/download/play.html) · [Read the study](https://bio-rl-replication.daringyew4096.chatgpt.site) · [Data and scoring](docs/DATA.md)

## Play in a minute

1. Download **play.html** above and open the saved file in your browser. It runs locally, without an account, server, model or API key.
2. Start with **A · Tight budget**. Select **Price first**, then **Buy selected**. Leave the report at 10 claims and 40% confidence. Submit and note the reward.
3. Select **New attempt**. Repeat with **Balanced**. Then try choosing your own bundles. How much does confidence change the penalty for a miss?

![The OneK1K browser exercise with a catalogue of pooled bundles, confidence slider and suggested reports](docs/preview.png)

## Three cases

| Start here | Credits | Bundle prices | Decision |
| --- | ---: | ---: | --- |
| [A · Tight budget](tasks/tight-budget) | 66 | 6 or 12 | How much evidence can you afford from both age groups in the same period? |
| [D · Period check](tasks/period-check) | 117 | 6 or 12 | Which differences survive comparison across collection periods? |
| [E · Price shock](tasks/price-shock) | 101 | 6 or 24 | Is it worth spending four times more on a different kind of evidence? |

These public practice variants use pooled OneK1K measurements, new splits and new targets. The case letters connect them to the research article. The original 336 agent scores apply to the original cases only. All public answers are inspectable, including in the HTML file. Keep these examples out of blind evaluations.

## Run locally with Python

Use Python 3.10 or newer. All Python examples use the standard library.

```bash
git clone https://github.com/zonko-ai/bio-rl-onek1k-starter.git
cd bio-rl-onek1k-starter
python3 play.py
python3 play.py --play tight-budget
```

At the prompt, try `catalogue`, `buy L01 L02`, `status` and `show 0`. You can buy again, inspect a suggested report with `preview`, then commit it with `submit`. Use `submit report.json` for your own report. Purchases are final within an attempt.

For a programmatic trial, pass your policy only the catalogue and its receipts.

```python
from play import DATA, Market, grade, load, order, suggest

root = DATA / "tight-budget"
lab = Market(load(root / "store.json"))
ids = order(lab.catalogue(), lab.remaining)
receipts = lab.buy(ids)
lab.submit(suggest(receipts))
print(grade(lab.report, load(root / "labels.json")))
```

The local edition is for practice. A Python process with access to this checkout can inspect the files. For agent isolation use the Harbor version.

## Run with Harbor

Each directory in [tasks](tasks) is a self-contained task. Use Docker with Compose v2 or later, Python and [uv](https://docs.astral.sh/uv/). The first run needs network access on the host to install Harbor and pull the base image.

```bash
uvx --from harbor==0.31.0 harbor run -p tasks/tight-budget -a oracle -y
uvx --from harbor==0.31.0 harbor run -p tasks -a oracle -n 1 -y
```

Harbor calls its packaged smoke-test player `oracle`. Here it uses visible evidence and can make mistakes. Expected rewards are **+0.184231**, **+0.029089** and **+0.145445** for A, D and E. The test requires no model. Each episode has one agent container, one stateful shop and a separate offline verifier. The shop records a receipt. The verifier grades that receipt without trusting a report file left in the agent workspace. A missed submission earns zero.

## What moves the score?

Run `python3 compare.py`. It tries 32 paired tie orders per case. Each pair uses the same tie order, ten claims and 40% confidence. The balanced rule buys from the least represented affordable group first. Price first chooses the cheapest affordable bundle and uses coverage to break price ties.

| Practice case | Balanced mean | Price-first mean | Balanced wins / ties / losses |
| --- | ---: | ---: | ---: |
| A | +0.1357 | +0.0061 | 32 / 0 / 0 |
| D | +0.0376 | −0.0400 | 31 / 0 / 1 |
| E | +0.0764 | −0.0230 | 28 / 1 / 3 |

These are fixed-rule checks on three selected examples. We used exploratory comparisons when choosing the examples. The trials reuse bundles and targets. They provide no estimate of training gains or generalization. In particular, the default tie order on D gives both rules the same score.

## Rebuild and test

```bash
python3 build_tasks.py
python3 build_web.py
python3 -m unittest discover -s checks
```

Edit the canonical files in `data/`, `src/` and `tools/` first. The build scripts write the portable `tasks/` directories and offline `play.html`. See [provenance and usage](NOTICE.md) before distributing derived material.
