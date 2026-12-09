import unittest

from itu.algs4.fundamentals.binary_search import index_of


class TestBinarySearch(unittest.TestCase):
    def test_found_first(self) -> None:
        self.assertEqual(index_of([1, 2, 3, 4, 5], 1), 0)

    def test_found_last(self) -> None:
        self.assertEqual(index_of([1, 2, 3, 4, 5], 5), 4)

    def test_found_middle(self) -> None:
        self.assertEqual(index_of([1, 2, 3, 4, 5], 3), 2)

    def test_not_found(self) -> None:
        self.assertEqual(index_of([1, 2, 3, 4, 5], 6), -1)

    def test_empty_array(self) -> None:
        self.assertEqual(index_of([], 1), -1)

    def test_single_element_found(self) -> None:
        self.assertEqual(index_of([42], 42), 0)

    def test_single_element_not_found(self) -> None:
        self.assertEqual(index_of([42], 7), -1)

    def test_strings(self) -> None:
        a = ["apple", "banana", "cherry", "date"]
        self.assertEqual(index_of(a, "cherry"), 2)
        self.assertEqual(index_of(a, "fig"), -1)

    def test_duplicates_returns_an_index(self) -> None:
        a = [1, 2, 2, 2, 3]
        idx = index_of(a, 2)
        self.assertIn(idx, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
