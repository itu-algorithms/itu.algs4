import unittest

from itu.algs4.errors.errors import UnsupportedOperationException
from itu.algs4.graphs.acyclic_sp import AcyclicSP
from itu.algs4.graphs.bellman_ford_sp import BellmanFordSP
from itu.algs4.graphs.dijkstra_sp import DijkstraSP
from itu.algs4.graphs.directed_edge import DirectedEdge
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph

_SPLike = DijkstraSP | BellmanFordSP | AcyclicSP


def _make_dag() -> EdgeWeightedDigraph:
    G = EdgeWeightedDigraph(5)
    for v, w, wt in [
        (0, 1, 5.0),
        (0, 2, 2.0),
        (2, 1, 1.0),
        (1, 3, 1.0),
        (2, 3, 5.0),
        (3, 4, 2.0),
        (1, 4, 6.0),
    ]:
        G.add_edge(DirectedEdge(v, w, wt))
    return G


_EXPECTED_DIST = [0.0, 3.0, 2.0, 4.0, 6.0]
_EXPECTED_PATH_4 = [(0, 2), (2, 1), (1, 3), (3, 4)]


class _Base:
    class SPMixin(unittest.TestCase):
        sp: _SPLike

        def test_dist_to_source_zero(self) -> None:
            self.assertAlmostEqual(self.sp.dist_to(0), 0.0)

        def test_dist_to_all_vertices(self) -> None:
            for v, expected in enumerate(_EXPECTED_DIST):
                with self.subTest(v=v):
                    self.assertAlmostEqual(self.sp.dist_to(v), expected)

        def test_has_path_to_all(self) -> None:
            for v in range(5):
                with self.subTest(v=v):
                    self.assertTrue(self.sp.has_path_to(v))

        def test_path_to_sequence(self) -> None:
            path = self.sp.path_to(4)
            self.assertIsNotNone(path)
            assert path is not None
            edges = [(e.from_vertex(), e.to_vertex()) for e in path]
            self.assertEqual(edges, _EXPECTED_PATH_4)


class TestDijkstraSP(_Base.SPMixin):
    def setUp(self) -> None:
        self.sp = DijkstraSP(_make_dag(), 0)


class TestAcyclicSP(_Base.SPMixin):
    def setUp(self) -> None:
        self.sp = AcyclicSP(_make_dag(), 0)


class TestBellmanFordSP(_Base.SPMixin):
    def setUp(self) -> None:
        self.sp = BellmanFordSP(_make_dag(), 0)

    def test_no_negative_cycle(self) -> None:
        assert isinstance(self.sp, BellmanFordSP)
        self.assertFalse(self.sp.has_negative_cycle())


class TestBellmanFordNegativeCycle(unittest.TestCase):
    def setUp(self) -> None:
        G = EdgeWeightedDigraph(4)
        for v, w, wt in [(0, 1, 1.0), (1, 2, 1.0), (2, 1, -3.0), (2, 3, 1.0)]:
            G.add_edge(DirectedEdge(v, w, wt))
        self.sp = BellmanFordSP(G, 0)

    def test_has_negative_cycle(self) -> None:
        self.assertTrue(self.sp.has_negative_cycle())

    def test_negative_cycle_stack_not_none(self) -> None:
        self.assertIsNotNone(self.sp.negative_cycle())

    def test_dist_to_raises_on_negative_cycle(self) -> None:
        with self.assertRaises(UnsupportedOperationException):
            self.sp.dist_to(3)


if __name__ == "__main__":
    unittest.main()
