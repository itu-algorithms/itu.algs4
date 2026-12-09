"""Regression tests for previously reported bugs."""

import subprocess
import sys
import unittest
from io import BytesIO
from unittest.mock import patch

from itu.algs4.errors.errors import IllegalArgumentException
from itu.algs4.fundamentals.stack import FixedCapacityStack, ResizingArrayStack, Stack
from itu.algs4.fundamentals.three_sum_fast import ThreeSumFast
from itu.algs4.fundamentals.two_sum_fast import TwoSumFast
from itu.algs4.graphs.breadth_first_paths import BreadthFirstPaths
from itu.algs4.graphs.digraph import Digraph
from itu.algs4.graphs.dijkstra_undirected_sp import DijkstraUndirectedSP
from itu.algs4.graphs.directed_dfs import DirectedDFS
from itu.algs4.graphs.edge import Edge
from itu.algs4.graphs.edge_weighted_graph import EdgeWeightedGraph
from itu.algs4.graphs.graph import Graph
from itu.algs4.graphs.topological import Topological
from itu.algs4.searching.linear_probing_hst import LinearProbingHashST
from itu.algs4.searching.sparse_vector import SparseVector
from itu.algs4.sorting.index_min_pq import IndexMinPQ
from itu.algs4.stdlib.binary_stdin import BinaryStdIn
from itu.algs4.strings import msd
from itu.algs4.strings.boyer_moore import BoyerMoore
from itu.algs4.strings.kmp import KMP
from itu.algs4.strings.rabin_karp import RabinKarp
from itu.algs4.strings.tst import TST


class VertexId(int):
    """Keep an equal vertex ID distinct even on interpreters that reuse integers."""


class TestStructureRegressions(unittest.TestCase):
    def test_index_min_pq_delete_preserves_heap_order(self) -> None:
        keys = [0, 3, 1, 4, 5, 6, 2]
        queue: IndexMinPQ[int] = IndexMinPQ(len(keys))
        for index, key in enumerate(keys):
            queue.insert(index, key)
        queue.delete(3)
        self.assertEqual([keys[queue.del_min()] for _ in range(6)], [0, 1, 2, 3, 5, 6])

    def test_two_sum_rejects_duplicate_values(self) -> None:
        with self.assertRaises(ValueError):
            TwoSumFast.count([4, -4, 4])
        self.assertEqual(TwoSumFast.count([4, -4, 0]), 1)

    def test_three_sum_rejects_duplicate_values(self) -> None:
        with self.assertRaises(ValueError):
            ThreeSumFast.count([4, 0, -4, 4])
        self.assertEqual(ThreeSumFast.count([4, 0, -4]), 1)

    def test_sparse_vector_reads_integer_coordinate(self) -> None:
        vector = SparseVector(1)
        vector.put(0, 1)
        self.assertEqual(vector.get(0), 1.0)

    def test_linked_stack_pops_none(self) -> None:
        stack: Stack[None] = Stack()
        stack.push(None)
        self.assertIsNone(stack.peek())
        self.assertEqual(list(stack), [None])
        self.assertIsNone(stack.pop())

    def test_fixed_capacity_stack_pops_none(self) -> None:
        stack: FixedCapacityStack[None] = FixedCapacityStack(1)
        stack.push(None)
        self.assertIsNone(stack.pop())

    def test_resizing_array_stack_pops_none(self) -> None:
        stack: ResizingArrayStack[None] = ResizingArrayStack()
        stack.push(None)
        self.assertEqual(list(stack), [None])
        self.assertIsNone(stack.pop())

    def test_hash_table_deletes_key_when_another_value_is_nan(self) -> None:
        table: LinearProbingHashST[int, float] = LinearProbingHashST()
        table.put(1, float("nan"))
        table.put(2, 2.0)
        table.delete(2)
        self.assertTrue(table.contains(1))
        self.assertFalse(table.contains(2))

    def test_tst_deletion_decrements_size(self) -> None:
        trie: TST[int] = TST()
        trie.put("a", 1)
        trie.put("ab", 2)
        trie.put("a", None)
        self.assertEqual(trie.size(), 1)
        self.assertIsNone(trie.get("a"))
        self.assertEqual(trie.get("ab"), 2)

    def test_tst_deleting_missing_key_is_no_op(self) -> None:
        trie: TST[int] = TST()
        trie.put("missing", None)
        self.assertEqual(trie.size(), 0)
        self.assertIsNone(trie.root)
        trie.put("present", 1)
        trie.put("missing", None)
        self.assertEqual(trie.size(), 1)
        self.assertEqual(list(trie.keys()), ["present"])


class TestGraphRegressions(unittest.TestCase):
    def test_weighted_graph_enumerates_self_loop_once(self) -> None:
        graph = EdgeWeightedGraph(1000)
        edge = Edge(900, VertexId(900), -1.0)
        graph.add_edge(edge)
        self.assertEqual(list(graph.edges()), [edge])

    def test_undirected_dijkstra_rejects_negative_self_loop(self) -> None:
        graph = EdgeWeightedGraph(1000)
        graph.add_edge(Edge(900, VertexId(900), -1.0))
        with self.assertRaises(IllegalArgumentException):
            DijkstraUndirectedSP(graph, 0)

    def test_directed_dfs_counts_overlapping_sources_once(self) -> None:
        graph = Digraph(2)
        graph.add_edge(0, 1)
        self.assertEqual(DirectedDFS(graph, 0, 1).count(), 2)

    def test_digraph_rejects_out_of_range_destination(self) -> None:
        graph = Digraph(1)
        with self.assertRaises(ValueError):
            graph.add_edge(0, 1)

    def test_breadth_first_path_rejects_negative_vertex(self) -> None:
        graph = Graph(2)
        graph.add_edge(0, 1)
        with self.assertRaises(ValueError):
            BreadthFirstPaths(graph, 0).path_to(-1)

    def test_topological_rank_of_cyclic_graph(self) -> None:
        graph = Digraph(1)
        graph.add_edge(0, 0)
        self.assertEqual(Topological(graph).rank(0), -1)

    def test_topological_rank_rejects_invalid_vertices_on_cyclic_graph(self) -> None:
        graph = Digraph(1)
        graph.add_edge(0, 0)
        topological = Topological(graph)
        for vertex in (-1, 1):
            with self.subTest(vertex=vertex), self.assertRaises(ValueError):
                topological.rank(vertex)

    def test_cpm_finish_time_includes_last_job_duration(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "itu.algs4.graphs.CPM"],
            input="1\n5.0 0\n",
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        self.assertRegex(result.stdout, r"(?m)^Finish time:\s+5\.0$")


class TestStringRegressions(unittest.TestCase):
    def test_rabin_karp_unicode_hash_collision(self) -> None:
        self.assertEqual(RabinKarp("ba").search("ašba"), 2)

    def test_msd_sorts_bucket_with_exhausted_strings(self) -> None:
        words = ["ab", *["a"] * 17, "aa", ""]
        expected = sorted(words)
        msd.sort(words)
        self.assertEqual(words, expected)

    def test_kmp_empty_pattern_matches_at_start(self) -> None:
        search = KMP("").search
        self.assertEqual(search("a"), 0)
        self.assertEqual(search(""), 0)

    def test_kmp_searches_unicode_text(self) -> None:
        self.assertEqual(KMP("a", radix=ord("😀") + 1).search("😀a"), 1)
        self.assertEqual(KMP("š", radix=ord("š") + 1).search("aš"), 1)

    def test_boyer_moore_searches_unicode_text(self) -> None:
        self.assertEqual(BoyerMoore("a", radix=ord("😀") + 1).search("😀a"), 1)
        self.assertEqual(BoyerMoore("š", radix=ord("š") + 1).search("aš"), 1)

    def test_string_search_validates_radix_and_characters(self) -> None:
        for algorithm in (KMP, BoyerMoore):
            with self.subTest(algorithm=algorithm.__name__):
                with self.assertRaisesRegex(ValueError, "radix must be positive"):
                    algorithm("", radix=0)
                with self.assertRaisesRegex(ValueError, "pattern.*outside"):
                    algorithm("š")
                with self.assertRaisesRegex(ValueError, "text.*outside"):
                    algorithm("a").search("ša")

    def test_lzw_round_trips_empty_input(self) -> None:
        command = [sys.executable, "-m", "itu.algs4.strings.lzw"]
        compressed = subprocess.run(
            [*command, "-"],
            input=b"",
            capture_output=True,
            check=True,
            timeout=30,
        ).stdout
        self.assertEqual(compressed, b"\x10\x00")
        restored = subprocess.run(
            [*command, "+"],
            input=compressed,
            capture_output=True,
            check=True,
            timeout=30,
        ).stdout
        self.assertEqual(restored, b"")


class TestInputRegressions(unittest.TestCase):
    def test_binary_read_char_rejects_incomplete_byte(self) -> None:
        with patch.multiple(BinaryStdIn, ins=BytesIO(b"\x80"), is_init=False, n=0, buffer_=0):
            self.assertTrue(BinaryStdIn.read_bool())
            with self.assertRaises(EOFError):
                BinaryStdIn.read_char()

    def assert_java_read_int_contract(self, setup: str) -> None:
        # stdio wraps stdin on import, so give each reader its own process stdin.
        script = (
            setup
            + """
while True:
    try:
        print(read_int())
    except ValueError:
        print("invalid")
    except EOFError:
        print("eof")
        break
"""
        )
        result = subprocess.run(
            [sys.executable, "-c", script],
            input="+0x10 +077 077 -077 -0x10 123abc 1_000 01,234 -2,147,483,648 "
            "+2,147,483,647 2147483648 -2147483649 ١٢٣ \U0001d7d9 42",
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "invalid",
                "77",
                "77",
                "-77",
                "invalid",
                "invalid",
                "invalid",
                "invalid",
                "-2147483648",
                "2147483647",
                "invalid",
                "invalid",
                "123",
                "invalid",
                "42",
                "eof",
            ],
        )

    def test_stdio_read_int_matches_java_decimal_contract(self) -> None:
        self.assert_java_read_int_contract(
            "from itu.algs4.stdlib import stdio\nread_int = stdio.readInt"
        )

    def test_instream_read_int_matches_java_decimal_contract(self) -> None:
        self.assert_java_read_int_contract(
            "from itu.algs4.stdlib.instream import InStream\nread_int = InStream().readInt"
        )

    def test_destroying_default_instream_leaves_stdin_open(self) -> None:
        script = """
import gc
import sys
from itu.algs4.stdlib.instream import InStream

stream = InStream()
del stream
gc.collect()
print(sys.stdin.readline(), end="")
"""
        result = subprocess.run(
            [sys.executable, "-c", script],
            input="still open\n",
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        self.assertEqual(result.stdout, "still open\n")
