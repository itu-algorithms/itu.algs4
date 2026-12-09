import unittest

from itu.algs4.graphs.digraph import Digraph
from itu.algs4.graphs.directed_cycle import DirectedCycle
from itu.algs4.graphs.directed_edge import DirectedEdge
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph
from itu.algs4.graphs.edge_weighted_directed_cycle import EdgeWeightedDirectedCycle
from itu.algs4.graphs.topological import Topological


def _make_dag_digraph() -> Digraph:
    G = Digraph(4)
    for v, w in [(0, 1), (0, 2), (1, 3), (2, 3)]:
        G.add_edge(v, w)
    return G


def _make_dag_ew() -> EdgeWeightedDigraph:
    G = EdgeWeightedDigraph(4)
    for v, w in [(0, 1), (0, 2), (1, 3), (2, 3)]:
        G.add_edge(DirectedEdge(v, w, 1.0))
    return G


def _make_cyclic_digraph() -> Digraph:
    G = Digraph(4)
    for v, w in [(0, 1), (1, 2), (2, 0), (2, 3)]:
        G.add_edge(v, w)
    return G


def _make_cyclic_ew() -> EdgeWeightedDigraph:
    G = EdgeWeightedDigraph(4)
    for v, w in [(0, 1), (1, 2), (2, 0), (2, 3)]:
        G.add_edge(DirectedEdge(v, w, 1.0))
    return G


class TestDAGNoCycle(unittest.TestCase):
    def test_directed_cycle_dag(self) -> None:
        self.assertFalse(DirectedCycle(_make_dag_digraph()).has_cycle())

    def test_ew_directed_cycle_dag(self) -> None:
        self.assertFalse(EdgeWeightedDirectedCycle(_make_dag_ew()).has_cycle())

    def test_topological_has_order(self) -> None:
        self.assertTrue(Topological(_make_dag_digraph()).has_order())

    def test_topological_rank_invariant(self) -> None:
        G = _make_dag_digraph()
        topo = Topological(G)
        for v in range(G.V()):
            for w in G.adj(v):
                self.assertLess(topo.rank(v), topo.rank(w))


class TestCyclicGraph(unittest.TestCase):
    def test_directed_cycle_cyclic(self) -> None:
        dc = DirectedCycle(_make_cyclic_digraph())
        self.assertTrue(dc.has_cycle())
        self.assertIsNotNone(dc.cycle())

    def test_ew_directed_cycle_cyclic(self) -> None:
        dc = EdgeWeightedDirectedCycle(_make_cyclic_ew())
        self.assertTrue(dc.has_cycle())
        self.assertIsNotNone(dc.cycle())

    def test_topological_no_order(self) -> None:
        self.assertFalse(Topological(_make_cyclic_digraph()).has_order())


if __name__ == "__main__":
    unittest.main()
