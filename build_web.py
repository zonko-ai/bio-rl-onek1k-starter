"""Bundle public inputs and public practice targets for offline play."""

import csv
import json

from compare import PAIRS, SCORES
from play import CATALOG, DATA, SEEDS, load, tie_order

base = DATA.parent
with SCORES.open() as stream:
    scores = {r["case"]: r for r in csv.DictReader(stream)}
with PAIRS.open() as stream:
    pairs = {(r["case"], int(r["seed"])): r for r in csv.DictReader(stream)}
payload = {}
orders = {}
for k, meta in CATALOG.items():
    store = load(DATA / k / "store.json")
    ids = store["lots"]
    orders[len(ids)] = {s: tie_order(ids, s) for s in SEEDS}
    payload[k] = {
        "store": store,
        "targets": load(DATA / k / "labels.json"),
        "meta": meta,
        "scores": scores[k],
        "pairs": [
            [float(pairs[k, s][rule]) for rule in ("balanced", "price_first")]
            for s in SEEDS
        ],
    }


def embed(data):
    return json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")


html = (base / "tools/play.html").read_text()
(base / "play.html").write_text(
    html.replace("/*PAYLOAD*/null", embed(payload)).replace(
        "/*ORDERS*/null", embed(orders)
    )
)
