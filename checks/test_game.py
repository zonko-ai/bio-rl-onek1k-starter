import json
from unittest import TestCase

from play import CASES, DATA, Market, episode, grade, load, suggest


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
        for case, hits in zip(CASES, [7, 3, 6]):
            self.assertEqual(episode(case)["held"], hits)
            self.assertEqual(episode(case), episode(case))
            self.assertEqual(episode(case, "empty")["reward"], 0)
