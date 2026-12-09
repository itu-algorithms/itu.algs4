import unittest

from itu.algs4.graphs.acyclic_lp import AcyclicLp
from itu.algs4.graphs.breadth_first_paths import BreadthFirstPaths, BreadthFirstPathsBook
from itu.algs4.graphs.depth_first_paths import DepthFirstPaths
from itu.algs4.graphs.directed_edge import DirectedEdge
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph
from itu.algs4.graphs.graph import Graph


def _make_undirected() -> Graph:
    G = Graph(5)
    for v, w in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]:
        G.add_edge(v, w)
    return G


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


class TestBreadthFirstPaths(unittest.TestCase):
    def setUp(self) -> None:
        self.bfs = BreadthFirstPaths(_make_undirected(), 0)

    def test_dist_to_all(self) -> None:
        expected = [0, 1, 1, 2, 3]
        for v, d in enumerate(expected):
            with self.subTest(v=v):
                self.assertAlmostEqual(self.bfs.dist_to(v), float(d))

    def test_has_path_to_all(self) -> None:
        for v in range(5):
            self.assertTrue(self.bfs.has_path_to(v))

    def test_path_to_source(self) -> None:
        path = self.bfs.path_to(0)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(vertices, [0])

    def test_path_to_adjacent(self) -> None:
        path = self.bfs.path_to(1)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(vertices, [0, 1])
        self.assertEqual(len(vertices), 2)

    def test_path_to_distance_two(self) -> None:
        path = self.bfs.path_to(3)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(len(vertices), 3)
        self.assertEqual(vertices[0], 0)
        self.assertEqual(vertices[-1], 3)

    def test_path_to_no_path(self) -> None:
        G = Graph(4)
        G.add_edge(0, 1)
        G.add_edge(2, 3)
        bfs = BreadthFirstPaths(G, 0)
        self.assertIsNone(bfs.path_to(2))
        self.assertIsNone(bfs.path_to(3))

    def test_invalid_vertex_in_dist_to(self) -> None:
        with self.assertRaises(ValueError):
            self.bfs.dist_to(-1)
        with self.assertRaises(ValueError):
            self.bfs.dist_to(5)

    def test_invalid_source_vertex(self) -> None:
        G = Graph(3)
        with self.assertRaises(ValueError):
            BreadthFirstPaths(G, -1)
        with self.assertRaises(ValueError):
            BreadthFirstPaths(G, 3)

    def test_single_vertex(self) -> None:
        G = Graph(1)
        bfs = BreadthFirstPaths(G, 0)
        self.assertTrue(bfs.has_path_to(0))
        self.assertAlmostEqual(bfs.dist_to(0), 0.0)
        path = bfs.path_to(0)
        self.assertIsNotNone(path)
        assert path is not None
        self.assertEqual(list(path), [0])

    def test_disconnected_graph(self) -> None:
        G = Graph(4)
        G.add_edge(0, 1)
        G.add_edge(2, 3)
        bfs = BreadthFirstPaths(G, 0)
        self.assertTrue(bfs.has_path_to(0))
        self.assertTrue(bfs.has_path_to(1))
        self.assertFalse(bfs.has_path_to(2))
        self.assertFalse(bfs.has_path_to(3))
        self.assertAlmostEqual(bfs.dist_to(0), 0.0)
        self.assertAlmostEqual(bfs.dist_to(1), 1.0)
        import math

        self.assertTrue(math.isinf(bfs.dist_to(2)))
        self.assertTrue(math.isinf(bfs.dist_to(3)))

    def test_self_loop(self) -> None:
        G = Graph(2)
        G.add_edge(0, 0)
        G.add_edge(0, 1)
        bfs = BreadthFirstPaths(G, 0)
        self.assertTrue(bfs.has_path_to(0))
        self.assertTrue(bfs.has_path_to(1))
        self.assertAlmostEqual(bfs.dist_to(0), 0.0)
        self.assertAlmostEqual(bfs.dist_to(1), 1.0)


class TestBreadthFirstPathsBook(unittest.TestCase):
    def setUp(self) -> None:
        self.bfs_book = BreadthFirstPathsBook(_make_undirected(), 0)

    def test_has_path_to_all(self) -> None:
        for v in range(5):
            self.assertTrue(self.bfs_book.has_path_to(v))

    def test_path_to_source(self) -> None:
        path = self.bfs_book.path_to(0)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(vertices, [0])

    def test_path_to_adjacent(self) -> None:
        path = self.bfs_book.path_to(1)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(len(vertices), 2)
        self.assertEqual(vertices[0], 0)
        self.assertEqual(vertices[-1], 1)

    def test_path_to_distant(self) -> None:
        path = self.bfs_book.path_to(4)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertEqual(vertices[0], 0)
        self.assertEqual(vertices[-1], 4)

    def test_path_to_no_path(self) -> None:
        G = Graph(4)
        G.add_edge(0, 1)
        G.add_edge(2, 3)
        bfs_book = BreadthFirstPathsBook(G, 0)
        self.assertFalse(bfs_book.has_path_to(2))
        self.assertFalse(bfs_book.has_path_to(3))
        self.assertIsNone(bfs_book.path_to(2))
        self.assertIsNone(bfs_book.path_to(3))


class TestDepthFirstPaths(unittest.TestCase):
    def setUp(self) -> None:
        self.dfs = DepthFirstPaths(_make_undirected(), 0)

    def test_has_path_to_all(self) -> None:
        for v in range(5):
            with self.subTest(v=v):
                self.assertTrue(self.dfs.has_path_to(v))

    def test_path_contains_source(self) -> None:
        path = self.dfs.path_to(4)
        self.assertIsNotNone(path)
        assert path is not None
        vertices = list(path)
        self.assertIn(0, vertices)
        self.assertIn(4, vertices)


class TestAcyclicLp(unittest.TestCase):
    def setUp(self) -> None:
        self.lp = AcyclicLp(_make_dag(), 0)

    def test_longest_path_to_4(self) -> None:
        self.assertAlmostEqual(self.lp.dist_to(4), 11.0)

    def test_has_path_to_all(self) -> None:
        for v in range(5):
            with self.subTest(v=v):
                self.assertTrue(self.lp.has_path_to(v))


if __name__ == "__main__":
    unittest.main()
