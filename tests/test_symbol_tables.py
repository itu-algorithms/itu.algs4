import unittest

from itu.algs4.searching.binary_search_st import BinarySearchST
from itu.algs4.searching.bst import BST
from itu.algs4.searching.linear_probing_hst import LinearProbingHashST
from itu.algs4.searching.red_black_bst import RedBlackBST
from itu.algs4.searching.seperate_chaining_hst import SeparateChainingHashST
from itu.algs4.searching.sequential_search_st import SequentialSearchST
from itu.algs4.searching.st import ST

# All symbol table implementations to test basic functionality (put, get, delete, contains).
# Includes both ordered (BST-based) and unordered (hash-based) implementations.
ST_IMPLEMENTATIONS = [
    BinarySearchST,
    BST,
    LinearProbingHashST,
    RedBlackBST,
    SeparateChainingHashST,
    SequentialSearchST,
    ST,
]

# Only ordered symbol table implementations that support min, max, ceiling, and floor operations.
# Hash-based implementations (LinearProbingHashST, SeparateChainingHashST) and unordered sequential
# search are excluded because they don't maintain key ordering.
ORDERED_ST_IMPLEMENTATIONS = [
    BinarySearchST,
    BST,
    RedBlackBST,
]


class TestSymbolTable(unittest.TestCase):
    def test_ordered_keys(self) -> None:
        for constructor in ORDERED_ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                self.assertEqual(list(st.keys()), [])
                self.assertEqual(list(st.keys(1, 3)), [])

                for key in (5, 1, 3, 2):
                    st.put(key, key)

                self.assertEqual(list(st.keys()), [1, 2, 3, 5])
                self.assertEqual(list(st.keys(lo=2, hi=3)), [2, 3])
                self.assertEqual(list(st.keys(0, 4)), [1, 2, 3])
                self.assertEqual(list(st.keys(3, 3)), [3])
                self.assertEqual(list(st.keys(5, 1)), [])

    def test_is_empty(self) -> None:
        for constructor in ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                self.assertTrue(st.is_empty())

    def test_delete(self) -> None:
        for constructor in ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                st.put("key1", "val1")
                st.put("key2", "val2")
                st.put("key3", "val3")
                st.delete("key3")
                st.delete("key2")
                st.delete("key1")
                self.assertTrue(st.is_empty())

    def test_put_get_delete(self) -> None:
        for constructor in ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                st.put("one", 1)
                self.assertEqual(st.get("one"), 1)
                self.assertTrue(st.contains("one"))
                st.delete("one")
                self.assertTrue(st.is_empty())

    def test_min_max(self) -> None:
        for constructor in ORDERED_ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                st.put("aaa", 1)
                st.put("bbb", 2)
                st.put("ccc", 3)
                st.put("ddd", 4)
                st.put("eee", 5)
                self.assertEqual(st.min(), "aaa")
                self.assertEqual(st.max(), "eee")

    def test_ceiling_floor(self) -> None:
        for constructor in ORDERED_ST_IMPLEMENTATIONS:
            with self.subTest(st=constructor.__name__):
                st = constructor()
                st.put("aaa", 1)
                st.put("bbb", 2)
                st.put("ccc", 3)
                st.put("ddd", 4)
                st.put("eee", 5)
                self.assertEqual(st.ceiling("ccc"), "ccc")
                self.assertEqual(st.ceiling("dad"), "ddd")
                self.assertEqual(st.floor("ccc"), "ccc")
                self.assertEqual(st.floor("dad"), "ccc")
