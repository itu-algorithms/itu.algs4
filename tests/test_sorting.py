import random
import unittest
from collections.abc import Callable

from itu.algs4.sorting import (
    heap,
    insertion_sort,
    merge,
    merge_bu,
    quick3way,
    quicksort,
    selection,
    shellsort,
)


class TestSorting(unittest.TestCase):
    """Property-based tests for all sorting algorithms."""

    def _test_sort(self, sort_fn: Callable[[list[int]], None], name: str) -> None:
        """Verify that sort_fn produces sorted output."""
        test_cases = [
            [],
            [1],
            list(range(1, 51)),
            list(range(50, 0, -1)),
            [7] * 100,
            random.sample(range(1000), 200),
            [random.randint(0, 20) for _ in range(200)],
        ]

        for data in test_cases:
            with self.subTest(sort=name, case=data[:3] if data else []):
                original = list(data)
                sort_fn(data)
                self.assertEqual(data, sorted(original))

    def test_insertion_sort(self) -> None:
        random.seed(42)
        self._test_sort(insertion_sort.sort, "insertion_sort")

    def test_selection_sort(self) -> None:
        random.seed(42)
        self._test_sort(selection.sort, "selection")

    def test_shellsort(self) -> None:
        random.seed(42)
        self._test_sort(shellsort.sort, "shellsort")

    def test_merge_sort(self) -> None:
        random.seed(42)
        self._test_sort(merge.sort, "merge")

    def test_merge_bu_sort(self) -> None:
        random.seed(42)
        self._test_sort(merge_bu.sort, "merge_bu")

    def test_quicksort(self) -> None:
        random.seed(42)
        self._test_sort(quicksort.sort, "quicksort")

    def test_quick3way_sort(self) -> None:
        random.seed(42)
        self._test_sort(quick3way.sort, "quick3way")

    def test_heapsort(self) -> None:
        random.seed(42)
        self._test_sort(heap.sort, "heap")

    def test_quicksort_select(self) -> None:
        data = [3, 1, 4, 1, 5, 9, 2, 6]
        for k in range(len(data)):
            arr = list(data)
            result = quicksort.select(arr, k)
            sorted_data = sorted(data)
            self.assertEqual(result, sorted_data[k])

    def test_quicksort_select_single_element(self) -> None:
        arr = [42]
        result = quicksort.select(arr, 0)
        self.assertEqual(result, 42)

    def test_quicksort_is_sorted_true(self) -> None:
        arr = [1, 2, 3, 4, 5]
        self.assertTrue(quicksort.is_sorted(arr))

    def test_quicksort_is_sorted_false(self) -> None:
        arr = [1, 3, 2, 4, 5]
        self.assertFalse(quicksort.is_sorted(arr))

    def test_quicksort_is_sorted_empty(self) -> None:
        arr: list[int] = []
        self.assertTrue(quicksort.is_sorted(arr))

    def test_quicksort_is_sorted_single(self) -> None:
        arr = [42]
        self.assertTrue(quicksort.is_sorted(arr))


if __name__ == "__main__":
    unittest.main()
