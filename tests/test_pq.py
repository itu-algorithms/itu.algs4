import random
import unittest

from itu.algs4.sorting.index_min_pq import IndexMinPQ
from itu.algs4.sorting.max_pq import MaxPQ
from itu.algs4.sorting.min_pq import MinPQ


class TestMinPQ(unittest.TestCase):
    """Tests for MinPQ."""

    def test_basic_operations(self) -> None:
        """Insert and del_min returns elements in ascending order."""
        pq: MinPQ[int] = MinPQ(_max=10)
        values = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

        for v in values:
            pq.insert(v)

        result = []
        while not pq.is_empty():
            result.append(pq.del_min())

        self.assertEqual(result, sorted(values))

    def test_size_and_empty(self) -> None:
        """size() and is_empty() work correctly."""
        pq: MinPQ[int] = MinPQ(_max=5)
        self.assertEqual(pq.size(), 0)
        self.assertTrue(pq.is_empty())

        for i in range(5):
            pq.insert(i)
            self.assertEqual(pq.size(), i + 1)
            self.assertFalse(pq.is_empty())

        for i in range(5, 0, -1):
            pq.del_min()
            self.assertEqual(pq.size(), i - 1)

        self.assertTrue(pq.is_empty())

    def test_with_strings(self) -> None:
        """MinPQ works with any Comparable type."""
        pq: MinPQ[str] = MinPQ(_max=5)
        words = ["dog", "cat", "apple", "zebra"]

        for w in words:
            pq.insert(w)

        result = []
        while not pq.is_empty():
            result.append(pq.del_min())

        self.assertEqual(result, sorted(words))

    def test_many_elements(self) -> None:
        """Handles random insertions and deletions."""
        pq: MinPQ[int] = MinPQ(_max=100)
        random.seed(42)
        values = [random.randint(0, 1000) for _ in range(100)]

        for v in values:
            pq.insert(v)

        result = []
        while not pq.is_empty():
            result.append(pq.del_min())

        self.assertEqual(result, sorted(values))


class TestMaxPQ(unittest.TestCase):
    """Tests for MaxPQ."""

    def test_basic_operations(self) -> None:
        """Insert and del_max returns elements in descending order."""
        pq: MaxPQ[int] = MaxPQ(_max=10)
        values = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

        for v in values:
            pq.insert(v)

        result = []
        while not pq.is_empty():
            result.append(pq.del_max())

        self.assertEqual(result, sorted(values, reverse=True))

    def test_size_and_empty(self) -> None:
        """size() and is_empty() work correctly."""
        pq: MaxPQ[int] = MaxPQ(_max=5)
        self.assertEqual(pq.size(), 0)
        self.assertTrue(pq.is_empty())

        for i in range(5):
            pq.insert(i)
            self.assertEqual(pq.size(), i + 1)
            self.assertFalse(pq.is_empty())

        for i in range(5, 0, -1):
            pq.del_max()
            self.assertEqual(pq.size(), i - 1)

        self.assertTrue(pq.is_empty())

    def test_with_strings(self) -> None:
        """MaxPQ works with any Comparable type."""
        pq: MaxPQ[str] = MaxPQ(_max=5)
        words = ["dog", "cat", "apple", "zebra"]

        for w in words:
            pq.insert(w)

        result = []
        while not pq.is_empty():
            result.append(pq.del_max())

        self.assertEqual(result, sorted(words, reverse=True))

    def test_many_elements(self) -> None:
        """Handles random insertions and deletions."""
        pq: MaxPQ[int] = MaxPQ(_max=100)
        random.seed(42)
        values = [random.randint(0, 1000) for _ in range(100)]

        for v in values:
            pq.insert(v)

        result = []
        while not pq.is_empty():
            result.append(pq.del_max())

        self.assertEqual(result, sorted(values, reverse=True))


class TestIndexMinPQ(unittest.TestCase):
    """Tests for IndexMinPQ."""

    def test_basic_operations(self) -> None:
        """Insert and del_min returns indices of elements in key order."""
        pq: IndexMinPQ[int] = IndexMinPQ(10)
        keys = {0: 5, 1: 3, 2: 7, 3: 1, 4: 9}

        for idx, key in keys.items():
            pq.insert(idx, key)

        result = []
        while not pq.is_empty():
            result.append(pq.del_min())

        expected_indices = sorted(keys.keys(), key=lambda i: keys[i])
        self.assertEqual(result, expected_indices)

    def test_size_and_empty(self) -> None:
        """size() and is_empty() work correctly."""
        pq: IndexMinPQ[int] = IndexMinPQ(5)
        self.assertEqual(pq.size(), 0)
        self.assertTrue(pq.is_empty())

        for i in range(5):
            pq.insert(i, i * 2)
            self.assertEqual(pq.size(), i + 1)
            self.assertFalse(pq.is_empty())

        for i in range(5, 0, -1):
            pq.del_min()
            self.assertEqual(pq.size(), i - 1)

        self.assertTrue(pq.is_empty())

    def test_contains_and_delete(self) -> None:
        """contains() works before and after delete()."""
        pq: IndexMinPQ[int] = IndexMinPQ(5)
        pq.insert(0, 10)
        pq.insert(1, 20)
        pq.insert(2, 30)

        self.assertTrue(pq.contains(0))
        self.assertTrue(pq.contains(1))

        pq.delete(1)

        self.assertTrue(pq.contains(0))
        self.assertFalse(pq.contains(1))
        self.assertTrue(pq.contains(2))

    def test_change_key(self) -> None:
        """change_key affects min ordering."""
        pq: IndexMinPQ[int] = IndexMinPQ(5)
        pq.insert(0, 5)
        pq.insert(1, 3)
        pq.insert(2, 7)

        pq.change_key(0, 1)

        result = []
        while not pq.is_empty():
            result.append(pq.del_min())

        self.assertEqual(result, [0, 1, 2])

    def test_many_elements(self) -> None:
        """del_min extracts indices in non-decreasing key order."""
        pq: IndexMinPQ[int] = IndexMinPQ(100)
        random.seed(42)

        keys = {i: random.randint(0, 1000) for i in range(100)}
        for idx, key in keys.items():
            pq.insert(idx, key)

        extracted_keys = []
        while not pq.is_empty():
            idx = pq.del_min()
            extracted_keys.append(keys[idx])

        self.assertEqual(extracted_keys, sorted(extracted_keys))


if __name__ == "__main__":
    unittest.main()
