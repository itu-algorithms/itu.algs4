import tempfile
import unittest

from itu.algs4.graphs.digraph import Digraph
from itu.algs4.graphs.directed_edge import DirectedEdge
from itu.algs4.graphs.edge import Edge
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph
from itu.algs4.graphs.edge_weighted_graph import EdgeWeightedGraph
from itu.algs4.graphs.graph import Graph
from itu.algs4.stdlib.instream import InStream


class TestGraph(unittest.TestCase):
    def test_v_e_degree(self) -> None:
        G = Graph(4)
        G.add_edge(0, 1)
        G.add_edge(0, 2)
        self.assertEqual(G.V(), 4)
        self.assertEqual(G.E(), 2)
        self.assertEqual(G.degree(0), 2)
        self.assertEqual(G.degree(3), 0)

    def test_constructor_negative_vertices(self) -> None:
        with self.assertRaises(ValueError):
            Graph(-1)

    def test_constructor_zero_vertices(self) -> None:
        G = Graph(0)
        self.assertEqual(G.V(), 0)
        self.assertEqual(G.E(), 0)

    def test_adj(self) -> None:
        G = Graph(4)
        G.add_edge(0, 1)
        G.add_edge(0, 2)
        adj_0 = list(G.adj(0))
        self.assertIn(1, adj_0)
        self.assertIn(2, adj_0)
        self.assertEqual(len(adj_0), 2)

    def test_adj_invalid_vertex(self) -> None:
        G = Graph(3)
        with self.assertRaises(ValueError):
            G.adj(-1)
        with self.assertRaises(ValueError):
            G.adj(3)

    def test_degree_invalid_vertex(self) -> None:
        G = Graph(3)
        with self.assertRaises(ValueError):
            G.degree(-1)
        with self.assertRaises(ValueError):
            G.degree(3)

    def test_parallel_edges(self) -> None:
        G = Graph(3)
        G.add_edge(0, 1)
        G.add_edge(0, 1)
        self.assertEqual(G.E(), 2)
        self.assertEqual(G.degree(0), 2)
        self.assertEqual(G.degree(1), 2)

    def test_self_loop(self) -> None:
        G = Graph(3)
        G.add_edge(0, 0)
        self.assertEqual(G.E(), 1)
        self.assertEqual(G.degree(0), 2)

    def test_repr(self) -> None:
        G = Graph(2)
        G.add_edge(0, 1)
        repr_str = repr(G)
        self.assertIn("2 vertices", repr_str)
        self.assertIn("1 edges", repr_str)
        self.assertIn("0 :", repr_str)
        self.assertIn("1 :", repr_str)

    def test_from_graph_copy(self) -> None:
        G1 = Graph(4)
        G1.add_edge(0, 1)
        G1.add_edge(1, 2)
        G1.add_edge(2, 3)
        G2 = Graph.from_graph(G1)
        self.assertEqual(G2.V(), G1.V())
        self.assertEqual(G2.E(), G1.E())
        self.assertEqual(G2.degree(0), G1.degree(0))
        self.assertEqual(G2.degree(1), G1.degree(1))
        self.assertIn(1, list(G2.adj(0)))
        self.assertIn(0, list(G2.adj(1)))

    def test_from_graph_independent(self) -> None:
        G1 = Graph(3)
        G1.add_edge(0, 1)
        G2 = Graph.from_graph(G1)
        G2.add_edge(1, 2)
        self.assertEqual(G1.E(), 1)
        self.assertEqual(G2.E(), 2)

    def test_from_stream_basic(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            f.write("4\n2\n0 1\n2 3\n")
            f.flush()
            temp_path = f.name
        try:
            stream = InStream(temp_path)
            G = Graph.from_stream(stream)
            self.assertEqual(G.V(), 4)
            self.assertEqual(G.E(), 2)
            self.assertIn(1, list(G.adj(0)))
            self.assertIn(0, list(G.adj(1)))
            self.assertIn(3, list(G.adj(2)))
            self.assertIn(2, list(G.adj(3)))
        finally:
            import os

            os.unlink(temp_path)

    def test_from_stream_zero_edges(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            f.write("3\n0\n")
            f.flush()
            temp_path = f.name
        try:
            stream = InStream(temp_path)
            G = Graph.from_stream(stream)
            self.assertEqual(G.V(), 3)
            self.assertEqual(G.E(), 0)
        finally:
            import os

            os.unlink(temp_path)

    def test_from_stream_negative_vertices(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            f.write("-1\n0\n")
            f.flush()
            temp_path = f.name
        try:
            stream = InStream(temp_path)
            with self.assertRaises(ValueError):
                Graph.from_stream(stream)
        finally:
            import os

            os.unlink(temp_path)

    def test_from_stream_negative_edges(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            f.write("3\n-1\n")
            f.flush()
            temp_path = f.name
        try:
            stream = InStream(temp_path)
            with self.assertRaises(ValueError):
                Graph.from_stream(stream)
        finally:
            import os

            os.unlink(temp_path)

    def test_from_stream_invalid_vertex(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            f.write("3\n1\n0 5\n")
            f.flush()
            temp_path = f.name
        try:
            stream = InStream(temp_path)
            with self.assertRaises(ValueError):
                Graph.from_stream(stream)
        finally:
            import os

            os.unlink(temp_path)


class TestDigraph(unittest.TestCase):
    def test_v_e(self) -> None:
        G = Digraph(3)
        G.add_edge(0, 1)
        G.add_edge(1, 2)
        self.assertEqual(G.V(), 3)
        self.assertEqual(G.E(), 2)

    def test_reverse(self) -> None:
        G = Digraph(3)
        G.add_edge(0, 1)
        G.add_edge(1, 2)
        R = G.reverse()
        self.assertIn(0, list(R.adj(1)))
        self.assertIn(1, list(R.adj(2)))
        self.assertEqual(list(R.adj(0)), [])


class TestEdge(unittest.TestCase):
    def test_either_other_weight(self) -> None:
        e = Edge(2, 5, 3.7)
        v = e.either()
        self.assertEqual(e.other(v), 5 if v == 2 else 2)
        self.assertAlmostEqual(e.weight(), 3.7)


class TestDirectedEdge(unittest.TestCase):
    def test_from_to_weight(self) -> None:
        e = DirectedEdge(1, 3, 2.5)
        self.assertEqual(e.from_vertex(), 1)
        self.assertEqual(e.to_vertex(), 3)
        self.assertAlmostEqual(e.weight(), 2.5)


class TestEdgeWeightedGraph(unittest.TestCase):
    def test_v_e(self) -> None:
        G = EdgeWeightedGraph(4)
        G.add_edge(Edge(0, 1, 1.0))
        G.add_edge(Edge(2, 3, 2.0))
        self.assertEqual(G.V(), 4)
        self.assertEqual(G.E(), 2)


class TestEdgeWeightedDigraph(unittest.TestCase):
    def test_v_e(self) -> None:
        G = EdgeWeightedDigraph(3)
        G.add_edge(DirectedEdge(0, 1, 1.0))
        self.assertEqual(G.V(), 3)
        self.assertEqual(G.E(), 1)


if __name__ == "__main__":
    unittest.main()
