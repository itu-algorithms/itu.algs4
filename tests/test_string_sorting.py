import random
import unittest

from itu.algs4.strings import lsd, msd, quick3string


class TestStringSorting(unittest.TestCase):
    """Tests for string sorting algorithms."""

    def test_lsd_sort(self) -> None:
        """LSD radix sort with fixed-width strings."""
        random.seed(42)
        test_cases = [
            ["ba", "ab"],
            ["ba", "ab", "ca"],
            ["aaa", "aaa", "bbb"],
            ["cb", "aa", "dc", "ab", "ba"],
            [f"{random.randint(0, 99):02d}" for _ in range(20)],
        ]
        for data in test_cases:
            with self.subTest(case=data[:2] if data else []):
                original = list(data)
                if data:
                    lsd.sort(data, len(data[0]))
                    self.assertEqual(data, sorted(original))

    def test_lsd_sort_single_element(self) -> None:
        """LSD sort with single element."""
        data = ["xyz"]
        lsd.sort(data, 3)
        self.assertEqual(data, ["xyz"])

    def test_lsd_sort_single_char(self) -> None:
        """LSD sort with single character strings."""
        data = ["d", "a", "c", "b"]
        lsd.sort(data, 1)
        self.assertEqual(data, ["a", "b", "c", "d"])

    def test_lsd_sort_reverse_order(self) -> None:
        """LSD sort with reverse-ordered strings."""
        data = ["zzz", "yyy", "xxx"]
        lsd.sort(data, 3)
        self.assertEqual(data, ["xxx", "yyy", "zzz"])

    def test_lsd_sort_all_same(self) -> None:
        """LSD sort with all identical strings."""
        data = ["aaa", "aaa", "aaa"]
        lsd.sort(data, 3)
        self.assertEqual(data, ["aaa", "aaa", "aaa"])

    def test_lsd_sort_longer_strings(self) -> None:
        """LSD sort with longer strings."""
        data = ["dcba", "cabd", "abcd", "badc"]
        lsd.sort(data, 4)
        self.assertEqual(data, sorted(["dcba", "cabd", "abcd", "badc"]))


class TestMSDSort(unittest.TestCase):
    """Tests for MSD radix sort."""

    def test_msd_empty(self) -> None:
        """Empty array."""
        data: list[str] = []
        msd.sort(data)
        self.assertEqual(data, [])

    def test_msd_single(self) -> None:
        """Single element."""
        data = ["hello"]
        original = list(data)
        msd.sort(data)
        self.assertEqual(data, original)

    def test_msd_small_sorted(self) -> None:
        """Small sorted array (no recursion past cutoff)."""
        data = ["ab", "ba", "aa"]
        original = list(data)
        msd.sort(data)
        self.assertEqual(data, sorted(original))

    def test_msd_recurse_with_prefix(self) -> None:
        """Force recursion with shared prefix (triggers lo > 0 bug)."""
        data = [
            "aaa",
            "aab",
            "aba",
            "abb",
            "baa",
            "bab",
            "bba",
            "bbb",
            "aac",
            "aad",
            "abe",
            "abf",
            "bac",
            "bad",
            "bbe",
            "bbf",
            "aag",
            "aah",
            "abg",
            "abh",
        ]
        original = list(data)
        msd.sort(data)
        self.assertEqual(data, sorted(original))

    def test_msd_duplicates(self) -> None:
        """All identical strings."""
        data = ["aaa", "aaa", "aaa", "aaa"]
        original = list(data)
        msd.sort(data)
        self.assertEqual(data, original)

    def test_msd_reverse(self) -> None:
        """Reverse-sorted input."""
        data = ["zzz", "zza", "zaz", "yzz"]
        original = list(data)
        msd.sort(data)
        self.assertEqual(data, sorted(original))


class TestQuick3StringSort(unittest.TestCase):
    """Tests for 3-way radix quicksort."""

    def test_quick3string_empty(self) -> None:
        """Empty array."""
        data: list[str] = []
        quick3string.sort(data)
        self.assertEqual(data, [])

    def test_quick3string_single(self) -> None:
        """Single element."""
        data = ["hello"]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(data, original)

    def test_quick3string_sorted(self) -> None:
        """Already sorted."""
        data = ["aa", "ab", "ba", "bb"]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(data, sorted(original))

    def test_quick3string_reverse(self) -> None:
        """Reverse-sorted input."""
        data = ["zzz", "zza", "zaz", "azz"]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(data, sorted(original))

    def test_quick3string_all_equal(self) -> None:
        """All identical strings."""
        data = ["aaa", "aaa", "aaa", "aaa"]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(data, original)

    def test_quick3string_mixed_lengths(self) -> None:
        """Mixed string lengths including empty string."""
        data = ["", "a", "ab", "b", "", "aaa", "bb"]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(data, sorted(original))

    def test_quick3string_long_random(self) -> None:
        """Long random list of variable-length strings."""
        random.seed(42)
        data = ["".join(random.choices("abc", k=random.randint(0, 5))) for _ in range(30)]
        original = list(data)
        quick3string.sort(data)
        self.assertEqual(quick3string.is_sorted(data), True)
        self.assertEqual(data, sorted(original))


if __name__ == "__main__":
    unittest.main()
