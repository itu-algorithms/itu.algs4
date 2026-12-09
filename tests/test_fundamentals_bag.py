import unittest

from itu.algs4.fundamentals.bag import Bag


class TestBag(unittest.TestCase):
    def test_add_and_size(self) -> None:
        b: Bag[int] = Bag()
        for x in [1, 2, 3]:
            b.add(x)
        self.assertEqual(b.size(), 3)

    def test_iter_contains_all(self) -> None:
        b: Bag[int] = Bag()
        for x in [1, 2, 3, 4, 5]:
            b.add(x)
        self.assertEqual(set(b), {1, 2, 3, 4, 5})

    def test_allows_duplicates(self) -> None:
        b: Bag[int] = Bag()
        b.add(3)
        b.add(3)
        self.assertEqual(list(b).count(3), 2)

    def test_iter_len_matches_size(self) -> None:
        b: Bag[int] = Bag()
        for x in range(10):
            b.add(x)
        self.assertEqual(len(list(b)), b.size())

    def test_is_empty_true(self) -> None:
        b: Bag[int] = Bag()
        self.assertTrue(b.is_empty())

    def test_is_empty_false(self) -> None:
        b: Bag[int] = Bag()
        b.add(1)
        self.assertFalse(b.is_empty())

    def test_len(self) -> None:
        b: Bag[int] = Bag()
        self.assertEqual(len(b), 0)
        b.add(1)
        self.assertEqual(len(b), 1)
        b.add(2)
        b.add(3)
        self.assertEqual(len(b), 3)

    def test_repr(self) -> None:
        b: Bag[int] = Bag()
        self.assertEqual(repr(b), "{}")
        b.add(1)
        repr_str = repr(b)
        self.assertIn("1", repr_str)
        self.assertTrue(repr_str.startswith("{"))
        self.assertTrue(repr_str.endswith("}"))


if __name__ == "__main__":
    unittest.main()
