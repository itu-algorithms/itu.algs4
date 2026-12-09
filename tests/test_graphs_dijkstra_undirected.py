import unittest

from itu.algs4.errors.errors import IllegalArgumentException
from itu.algs4.graphs.dijkstra_undirected_sp import DijkstraUndirectedSP
from itu.algs4.graphs.edge import Edge
from itu.algs4.graphs.edge_weighted_graph import EdgeWeightedGraph


def _make_graph() -> EdgeWeightedGraph:
    G = EdgeWeightedGraph(5)
    for v, w, wt in [
        (0, 1, 1.0),
        (0, 2, 4.0),
        (1, 2, 2.0),
        (1, 3, 5.0),
        (2, 3, 3.0),
        (2, 4, 7.0),
        (3, 4, 6.0),
    ]:
        G.add_edge(Edge(v, w, wt))
    return G


_EXPECTED_DIST = [0.0, 1.0, 3.0, 6.0, 10.0]


class TestDijkstraUndirectedSP(unittest.TestCase):
    def setUp(self) -> None:
        self.sp = DijkstraUndirectedSP(_make_graph(), 0)

    def test_dist_to_all_vertices(self) -> None:
        for v, expected in enumerate(_EXPECTED_DIST):
            with self.subTest(v=v):
                self.assertAlmostEqual(self.sp.dist_to(v), expected)

    def test_path_to_sequence(self) -> None:
        path = self.sp.path_to(4)
        self.assertIsNotNone(path)
        assert path is not None
        vertices: set[int] = set()
        for e in path:
            vertices.add(e.either())
            vertices.add(e.other(e.either()))
        self.assertIn(0, vertices)
        self.assertIn(4, vertices)

    def test_negative_weight_raises(self) -> None:
        G = EdgeWeightedGraph(2)
        G.add_edge(Edge(0, 1, -1.0))
        with self.assertRaises(IllegalArgumentException):
            DijkstraUndirectedSP(G, 0)


if __name__ == "__main__":
    unittest.main()
