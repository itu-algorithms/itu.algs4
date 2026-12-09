import random
import typing
import unittest

from itu.algs4.errors.errors import NoSuchElementException
from itu.algs4.searching.red_black_bst import RedBlackBST


class TestRedBlackBSTMethods(unittest.TestCase):
    def setUp(self) -> None:
        self.st: RedBlackBST[int, int] = RedBlackBST()

    def test_empty(self) -> None:
        self.assertTrue(self.st.is_empty())
        self.st.put(0, 0)
        self.assertFalse(self.st.is_empty())

    def test_size(self) -> None:
        for i in range(10):
            self.assertEqual(i, self.st.size())
            self.st.put(i, i)

        for i in range(10):
            self.assertEqual(10, self.st.size())
            self.st.put(i, i + 1)  # key already there: no change in size

        for i in reversed(range(10)):
            self.assertEqual(i + 1, self.st.size())
            self.st.delete(i)

        self.assertEqual(0, self.st.size())

    def test_rank_select(self) -> None:
        for i in range(0, 2**8 + 2, 2):
            self.st.put(i, i)
            self.assertEqual(0, self.st.min())
            self.assertEqual(i, self.st.max())
            self.assertEqual(i, self.st.select(i // 2))
            self.assertEqual(i // 2, self.st.rank(i))

    def test_floor_and_ceiling(self) -> None:
        self.st.put(0, 0)
        self.st.put(2, 2)
        self.assertEqual(0, self.st.floor(0))
        self.assertEqual(0, self.st.floor(1))
        self.assertEqual(2, self.st.floor(2))
        self.assertEqual(2, self.st.floor(3))
        self.assertEqual(0, self.st.ceiling(-1))
        self.assertEqual(0, self.st.ceiling(0))
        self.assertEqual(2, self.st.ceiling(1))
        self.assertEqual(2, self.st.ceiling(2))

    def test_exceptions(self) -> None:
        with self.assertRaises(NoSuchElementException):
            self.st.min()
        with self.assertRaises(NoSuchElementException):
            self.st.max()
        with self.assertRaises(NoSuchElementException):
            self.st.floor(0)
        with self.assertRaises(NoSuchElementException):
            self.st.ceiling(0)
        self.st.put(0, 0)
        with self.assertRaises(NoSuchElementException):
            self.st.floor(-1)
        with self.assertRaises(NoSuchElementException):
            self.st.ceiling(1)


class LargerRedBlackBSTMethods(unittest.TestCase):
    L: typing.ClassVar = [1, 3, 6, 7, 10, 13, 16]

    def setUp(self) -> None:
        self.st: RedBlackBST[int, int] = RedBlackBST()
        for x in self.L:
            self.st.put(x, x)

    def test_put_and_get(self) -> None:
        st = self.st
        for x in st.keys():
            self.assertEqual(st.get(x), x)
        for x in st.keys():
            val = st.get(x)
            assert val is not None
            st.put(x, val - 1)
        for x in st.keys():
            val = st.get(x)
            assert val is not None
            self.assertEqual(val, x - 1)
        self.assertIsNone(st.get(2))
        st.put(2, 2)
        self.assertEqual(2, st.get(2))

    def test_keys(self) -> None:
        i = 0
        for k in self.st.keys():
            self.assertEqual(k, self.L[i])
            i += 1

    def test_min(self) -> None:
        self.assertEqual(self.st.min(), min(self.L))

    def test_max(self) -> None:
        self.assertEqual(self.st.max(), max(self.L))

    def test_delete_min(self) -> None:
        self.st.delete_min()
        self.assertEqual(self.st.min(), min(self.L[1:]))

    def test_delete_max(self) -> None:
        self.st.delete_max()
        self.assertEqual(self.st.max(), max(self.L[:-1]))

    def test_range(self) -> None:
        T = [6, 7, 10, 13]
        i = 0
        for k in self.st.keys_range(5, 13):
            self.assertEqual(k, T[i])
            i += 1


class HugeRedBlackBSTMethods(unittest.TestCase):
    def setUp(self) -> None:
        random.seed(0)

        self.L = random.sample(range(10**6), 10**4)
        self.S = sorted(self.L)
        self.st: RedBlackBST[int, int] = RedBlackBST()
        for x in self.L:
            self.st.put(x, x)

    def test_put_and_get(self) -> None:
        st = self.st
        for x in st.keys():
            self.assertEqual(st.get(x), x)
        for x in st.keys():
            val = st.get(x)
            assert val is not None
            st.put(x, val - 1)
        for x in st.keys():
            val = st.get(x)
            assert val is not None
            self.assertEqual(val, x - 1)

    def test_keys(self) -> None:
        i = 0
        for k in self.st.keys():
            self.assertEqual(k, self.S[i])
            i += 1

    def test_min(self) -> None:
        self.assertEqual(self.st.min(), min(self.L))

    def test_max(self) -> None:
        self.assertEqual(self.st.max(), max(self.L))

    def test_delete_min(self) -> None:
        self.st.delete_min()
        self.assertEqual(self.st.min(), min(self.S[1:]))

    def test_delete_max(self) -> None:
        self.st.delete_max()
        self.assertEqual(self.st.max(), max(self.S[:-1]))

    def test_min_priority_queue(self) -> None:
        i = 0
        while not self.st.is_empty():
            self.assertEqual(self.S[i], self.st.min())
            self.st.delete_min()
            i += 1

    def test_max_priority_queue(self) -> None:
        i = len(self.S) - 1
        while not self.st.is_empty():
            self.assertEqual(self.S[i], self.st.max())
            self.st.delete_max()
            i -= 1

    def test_flights(self) -> None:
        st: RedBlackBST[str, str] = RedBlackBST()
        schedule = [
            ["09:00:00", "Chicago"],
            ["09:00:03", "Phoenix"],
            ["09:00:13", "Houston"],
            ["09:00:59", "Chicago"],
            ["09:01:10", "Houston"],
            ["09:03:13", "Chicago"],
            ["09:10:11", "Seattle"],
            ["09:10:25", "Seattle"],
            ["09:14:25", "Phoenix"],
            ["09:19:32", "Chicago"],
            ["09:19:46", "Chicago"],
            ["09:21:05", "Chicago"],
            ["09:22:43", "Seattle"],
            ["09:22:54", "Seattle"],
            ["09:25:52", "Chicago"],
            ["09:35:21", "Chicago"],
            ["09:36:14", "Seattle"],
            ["09:37:44", "Phoenix"],
        ]
        for time, city in schedule:
            st.put(time, city)
        for time, city in schedule:
            self.assertEqual(city, st.get(time))
        self.assertEqual(len(st.keys()), len(schedule))
