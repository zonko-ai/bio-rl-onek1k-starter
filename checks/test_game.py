import json
from unittest import TestCase

from play import CASES, CATALOG, DATA, Market, episode, grade, load, suggest


class Game(TestCase):
    def setUp(self):
        self.lab = Market(load(DATA / "tight-budget" / "store.json"))
        self.keys = list(self.lab.catalogue())

    def test_bad_orders_are_atomic(self):
        for bad in (
            None,
            [],
            ["missing"],
            self.keys,
            [self.keys[0]] * 2,
            [self.keys[0], {}],
        ):
            before = self.lab.status()
            with self.assertRaises(ValueError):
                self.lab.buy(bad)
            self.assertEqual(before, self.lab.status())
        self.lab.buy([self.keys[0]])
        before = self.lab.status()
        with self.assertRaises(ValueError):
            self.lab.buy(self.keys[:2])
        self.assertEqual(before, self.lab.status())

    def test_terminal(self):
        self.lab.submit([])
        for method in (self.lab.buy, self.lab.submit):
            with self.assertRaises(ValueError):
                method([self.keys[0]])
        self.assertEqual(suggest({}), [])

    def test_catalogue_and_pack(self):
        for name in CASES:
            path = DATA / name
            labels = load(path / "labels.json")
            self.assertEqual(len(labels), 200)
            self.assertEqual(set(labels), {-1, 0, 1})
            self.assertEqual(sum(bool(x) for x in labels), 20)
            store = load(path / "store.json")
            self.assertEqual(store["case"], name)
            for row in store["lots"].values():
                self.assertEqual(set(row), {"period", "age", "price", "values"})
                self.assertTrue(
                    all(type(x) in (int, float) and abs(x) < 20 for x in row["values"])
                )
                self.assertEqual(len(row["values"]), 200)
            market = Market(store)
            self.assertNotIn("values", json.dumps(market.catalogue()))
            built = DATA.parent / "tasks" / name
            self.assertEqual(store, load(built / "environment/store.json"))
            self.assertEqual(labels, load(built / "tests/labels.json"))
            self.assertFalse((built / "environment/labels.json").exists())
            self.assertEqual(
                (built / "solution/policy.py").read_bytes(),
                (DATA.parent / "src/policy.py").read_bytes(),
            )

    def test_reports(self):
        c = dict(feature=1, direction="up", confidence=0.6)
        for bad in [
            None,
            {},
            [1],
            [c, c],
            [c | {"feature": True}],
            [c | {"direction": "?"}],
            [c | {"feature": 200}],
            [c | {"feature": -1}],
        ]:
            with self.assertRaises(ValueError):
                self.lab.submit(bad)
        for n in [True, -1, 2, float("nan"), float("inf"), "1"]:
            with self.assertRaises(ValueError):
                self.lab.submit([c | {"confidence": n}])
        self.assertFalse(self.lab.status()["submitted"])

    def test_score_boundaries(self):
        labels = [1] * 20 + [0] * 180

        def claims(start, end):
            return [
                dict(feature=i, direction="up", confidence=1) for i in range(start, end)
            ]

        self.assertEqual(grade(None, labels)["reward"], 0)
        self.assertEqual(grade([], labels)["reward"], 0)
        self.assertAlmostEqual(grade(claims(0, 20), labels)["reward"], 1)
        self.assertEqual(grade(claims(20, 200), labels)["reward"], -1)

    def test_replays(self):
        for case, hits in {
            "tight-budget": 7,
            "period-check": 3,
            "price-shock": 6,
        }.items():
            self.assertEqual(episode(case)["held"], hits)
        for case in CASES:
            self.assertGreater(episode(case)["reward"], 0)
            self.assertEqual(episode(case), episode(case))
            self.assertEqual(episode(case, "empty")["reward"], 0)

    def test_public_inventory(self):
        self.assertEqual(len(CASES), 32)
        self.assertEqual(set(CASES), {p.name for p in DATA.iterdir() if p.is_dir()})
        self.assertEqual(
            set(CASES),
            {p.name for p in (DATA.parent / "tasks").iterdir() if p.is_dir()},
        )
        self.assertEqual(len({r["partition"] for r in CATALOG.values()}), 21)
        self.assertEqual(len({r["population"] for r in CATALOG.values()}), 7)
        self.assertEqual(len({tuple(r["prices"]) for r in CATALOG.values()}), 5)
        designs = set()
        labels = set()
        for name, meta in CATALOG.items():
            store = load(DATA / name / "store.json")
            lots = store["lots"]
            labels.add(tuple(load(DATA / name / "labels.json")))
            self.assertEqual(len(lots), meta["bundles"])
            self.assertEqual(store["budget"], meta["credits"])
            self.assertEqual(list(lots), [f"L{i:02}" for i in range(1, len(lots) + 1)])
            low, high = meta["prices"]
            self.assertLessEqual(2 * (low + high), store["budget"])
            self.assertLess(store["budget"], sum(lot["price"] for lot in lots.values()))
            self.assertEqual(
                len({(lot["age"], lot["period"]) for lot in lots.values()}), 4
            )
            for lot in lots.values():
                discount = (lot["age"] == "old") == (
                    lot["period"] == meta["older_discount_period"]
                )
                self.assertEqual(lot["price"], low if discount else high)
            designs.add(
                (
                    meta["population"],
                    store["budget"],
                    low,
                    high,
                    meta["older_discount_period"],
                )
            )
            task = DATA.parent / "tasks" / name
            for folder in ("environment", "tests"):
                self.assertEqual(
                    (task / folder / "market.py").read_bytes(),
                    (DATA.parent / "src/market.py").read_bytes(),
                )
            self.assertIn(meta["population"], (task / "instruction.md").read_text())
        self.assertEqual(len(designs), len(CASES))
        self.assertEqual(len(labels), len(CASES))

    def test_public_replay_examples(self):
        self.assertAlmostEqual(episode("price-shock", pair=3)["reward"], -0.048482, 6)
        self.assertAlmostEqual(episode("price-shock", pair=25)["reward"], 0.300587, 6)
        self.assertAlmostEqual(
            episode("price-shock", pair=25, confidence=0.8)["reward"], 0.477892, 6
        )
        for n in [0, 33]:
            with self.assertRaises(ValueError):
                episode("price-shock", pair=n)
