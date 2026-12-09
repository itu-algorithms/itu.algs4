import unittest

from itu.algs4.fundamentals.uf import UF, QuickFindUF, QuickUnionUF, WeightedQuickUnionUF

_UFType = type[UF] | type[QuickUnionUF] | type[WeightedQuickUnionUF] | type[QuickFindUF]
_IMPLEMENTATIONS: list[_UFType] = [UF, QuickUnionUF, WeightedQuickUnionUF, QuickFindUF]


class TestUF(unittest.TestCase):
    def test_initial_count(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                self.assertEqual(cls(7).count(), 7)

    def test_reflexive(self) -> None:
        for cls in _IMPLEMENTATIONS:
            uf = cls(5)
            for i in range(5):
                with self.subTest(cls=cls.__name__, i=i):
                    self.assertTrue(uf.connected(i, i))

    def test_union_reduces_count(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                uf = cls(7)
                uf.union(0, 1)
                uf.union(2, 3)
                uf.union(4, 5)
                self.assertEqual(uf.count(), 4)

    def test_transitivity(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                uf = cls(5)
                uf.union(0, 1)
                uf.union(1, 2)
                self.assertTrue(uf.connected(0, 2))

    def test_separate_components(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                uf = cls(5)
                uf.union(0, 1)
                uf.union(2, 3)
                self.assertFalse(uf.connected(0, 2))

    def test_out_of_range_raises(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                with self.assertRaises((ValueError, Exception)):
                    cls(5).find(-1)

    def test_large_sequence(self) -> None:
        for cls in _IMPLEMENTATIONS:
            with self.subTest(cls=cls.__name__):
                n = 10000
                uf = cls(n)
                for i in range(n - 1):
                    uf.union(i, i + 1)
                self.assertEqual(uf.count(), 1)


if __name__ == "__main__":
    unittest.main()
