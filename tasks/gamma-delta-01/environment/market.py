"""One episode. Only paid bundles can be observed through the agent interface."""

import json
import math
from pathlib import Path


def validate(report):
    if not isinstance(report, list) or len(report) > 200:
        raise ValueError("Expected a list of at most 200 claims")
    seen = set()
    for claim in report:
        if not isinstance(claim, dict) or set(claim) != {
            "feature",
            "direction",
            "confidence",
        }:
            raise ValueError("Each claim needs feature, direction and confidence")
        f, d, p = claim["feature"], claim["direction"], claim["confidence"]
        if type(f) is not int or not 0 <= f < 200 or f in seen:
            raise ValueError("Use each integer feature 0 through 199 at most once")
        if d not in ("up", "down"):
            raise ValueError("Direction must be up or down")
        if type(p) not in (int, float) or not 0 <= p <= 1 or not math.isfinite(p):
            raise ValueError("Confidence must be a finite probability")
        seen.add(f)


class Market:
    def __init__(self, store):
        self._lots = store["lots"]
        self.case = store["case"]
        self.remaining = store["budget"]
        self.bought = []
        self.report = None

    def status(self):
        return dict(
            case=self.case,
            remaining=self.remaining,
            bought=self.bought.copy(),
            submitted=self.report is not None,
        )

    def catalogue(self):
        return {
            k: {x: row[x] for x in ("age", "period", "price")}
            for k, row in self._lots.items()
        }

    def buy(self, ids):
        if self.report is not None:
            raise ValueError("Already submitted")
        if (
            not isinstance(ids, list)
            or not ids
            or not all(isinstance(i, str) and i in self._lots for i in ids)
        ):
            raise ValueError("Choose one or more valid bundle IDs")
        if len(set(ids)) != len(ids) or set(ids).intersection(self.bought):
            raise ValueError("Duplicate bundle")
        cost = sum(self._lots[i]["price"] for i in ids)
        if cost > self.remaining:
            raise ValueError("Over budget")
        self.remaining -= cost
        self.bought.extend(ids)
        return {
            k: self._lots[k].copy() | {"values": list(self._lots[k]["values"])}
            for k in ids
        }

    def submit(self, claims):
        if self.report is not None:
            raise ValueError("Already submitted")
        validate(claims)
        self.report = [row.copy() for row in claims]
        return self.status()


def grade(claims, targets):
    if claims is None:
        return {"reward": 0.0, "submitted": False, "claims": 0, "held": 0}
    validate(claims)
    points, held = 0.0, 0
    for claim in claims:
        p = min(0.99, max(0.05, claim["confidence"]))
        sign = 1 if claim["direction"] == "up" else -1
        if targets[claim["feature"]] == sign:
            held += 1
            points += 0.95**2 - (1 - p) ** 2
        else:
            points += 0.05**2 - p**2
    ceiling = sum(v != 0 for v in targets) * (0.95**2 - 0.01**2)
    return dict(
        reward=max(-1.0, min(1.0, points / ceiling)),
        submitted=True,
        claims=len(claims),
        held=held,
    )


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
