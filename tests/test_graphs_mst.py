import unittest

from itu.algs4.graphs.edge import Edge
from itu.algs4.graphs.edge_weighted_graph import EdgeWeightedGraph
from itu.algs4.graphs.kruskal_mst import KruskalMST
from itu.algs4.graphs.prim_mst import PrimMST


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


_MST_EDGES = {
    frozenset([0, 1]),
    frozenset([1, 2]),
    frozenset([2, 3]),
    frozenset([3, 4]),
}
_MST_WEIGHT = 12.0


def _edge_set(mst: PrimMST | KruskalMST) -> set[frozenset[int]]:
    return {frozenset([e.either(), e.other(e.either())]) for e in mst.edges()}


class TestMST(unittest.TestCase):
    def _run(self, cls: type[PrimMST] | type[KruskalMST]) -> None:
        mst = cls(_make_graph())
        with self.subTest(algo=cls.__name__, test="weight"):
            self.assertAlmostEqual(mst.weight(), _MST_WEIGHT)
        with self.subTest(algo=cls.__name__, test="edge_count"):
            self.assertEqual(len(list(mst.edges())), 4)
        with self.subTest(algo=cls.__name__, test="edge_set"):
            self.assertEqual(_edge_set(mst), _MST_EDGES)

    def test_prim(self) -> None:
        self._run(PrimMST)

    def test_kruskal(self) -> None:
        self._run(KruskalMST)

    def test_single_vertex(self) -> None:
        for cls in (PrimMST, KruskalMST):
            with self.subTest(algo=cls.__name__):
                self.assertAlmostEqual(cls(EdgeWeightedGraph(1)).weight(), 0.0)

    def test_disconnected_spanning_forest(self) -> None:
        G = EdgeWeightedGraph(4)
        G.add_edge(Edge(0, 1, 1.0))
        G.add_edge(Edge(2, 3, 2.0))
        for cls in (PrimMST, KruskalMST):
            with self.subTest(algo=cls.__name__):
                self.assertAlmostEqual(cls(G).weight(), 3.0)


if __name__ == "__main__":
    unittest.main()
