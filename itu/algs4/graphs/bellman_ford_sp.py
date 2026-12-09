# Created for BADS 2018
# See README.md for details
# Python 3
import sys

from itu.algs4.errors.errors import (
    IllegalArgumentException,
    UnsupportedOperationException,
)
from itu.algs4.fundamentals.queue import Queue
from itu.algs4.fundamentals.stack import Stack
from itu.algs4.graphs.directed_edge import DirectedEdge
from itu.algs4.graphs.edge_weighted_digraph import EdgeWeightedDigraph
from itu.algs4.graphs.edge_weighted_directed_cycle import EdgeWeightedDirectedCycle
from itu.algs4.stdlib.instream import InStream

try:
    q: Queue[int] = Queue()
    q.enqueue(1)
except AttributeError:
    print("ERROR - Could not import itu.algs4 queue")
    sys.exit(1)

#  Execution:    uv run bellman_ford_sp.py filename.txt s
#  Data files:   https://algs4.cs.princeton.edu/44sp/tinyEWDn.txt
#                https://algs4.cs.princeton.edu/44sp/mediumEWDnc.txt
#
#  Bellman-Ford shortest path algorithm. Computes the shortest path tree in
#  edge-weighted digraph G from vertex s, or finds a negative cost cycle
#  reachable from s.

"""
 The BellmanFordSP class represents a data type for solving the
 single-source shortest paths problem in edge-weighted digraphs with
 no negative cycles.
 The edge weights can be positive, negative, or zero.
 This class finds either a shortest path from the source vertex s
 to every other vertex or a negative cycle reachable from the source vertex.
 This implementation uses the Bellman-Ford-Moore algorithm.
 The constructor takes time proportional to V (V + E)
 in the worst case, where V is the number of vertices and E
 is the number of edges.
 Each call to distTo(int) and hasPathTo(int),
 hasNegativeCycle takes constant time;
 each call to pathTo(int) and negativeCycle()
 takes time proportional to length of the path returned.
"""


class BellmanFordSP:
    # Computes a shortest paths tree from s to every other vertex in
    # the edge-weighted digraph G.
    # @param G the acyclic digraph
    # @param s the source vertex
    # @throws IllegalArgumentException unless 0 <= s < V
    def __init__(self, G: EdgeWeightedDigraph, s: int) -> None:
        self._distTo = [sys.float_info.max] * G.V()  # distTo[v] = distance  of shortest s->v path
        self._edgeTo: list[DirectedEdge | None] = [
            None
        ] * G.V()  # edgeTo[v] = last edge on shortest s->v path
        self._onQueue = [False] * G.V()  # onQueue[v] = is v currently on the queue?
        self._queue: Queue[int] = Queue()  # queue of vertices to relax
        self._cost = 0  # number of calls to relax()
        self._cycle: Stack[DirectedEdge] | None = None  # negative cycle (or None if no such cycle)

        # Bellman-Ford algorithm
        self._distTo[s] = 0.0
        self._queue.enqueue(s)
        self._onQueue[s] = True
        while not self._queue.is_empty() and not self.has_negative_cycle():
            v = self._queue.dequeue()
            self._onQueue[v] = False
            self._relax(G, v)
        assert self._check(G, s)

    # relax vertex v and put other endpoints on queue if changed
    def _relax(self, G: EdgeWeightedDigraph, v: int) -> None:
        for e in G.adj(v):
            w = e.to_vertex()
            if self._distTo[w] > self._distTo[v] + e.weight():
                self._distTo[w] = self._distTo[v] + e.weight()
                self._edgeTo[w] = e
                if not self._onQueue[w]:
                    self._queue.enqueue(w)
                    self._onQueue[w] = True
            if self._cost % G.V() == 0:
                self._find_negative_cycle()
                if self.has_negative_cycle():
                    return  # found a negative cycle
            self._cost += 1

    # Is there a negative cycle reachable from the source vertex s?
    # @return true if there is a negative cycle reachable from the
    #    source vertex s, and false otherwise
    def has_negative_cycle(self) -> bool:
        return self._cycle is not None

    # Returns a negative cycle reachable from the source vertex s, or None
    # if there is no such cycle.
    # @return a negative cycle reachable from the soruce vertex s
    #    as an iterable of edges, and None if there is no such cycle
    def negative_cycle(self) -> Stack[DirectedEdge] | None:
        return self._cycle

    # by finding a cycle in predecessor graph
    def _find_negative_cycle(self) -> None:
        V = len(self._edgeTo)
        spt = EdgeWeightedDigraph(V)
        for v in range(V):
            edge = self._edgeTo[v]
            if edge is not None:
                spt.add_edge(edge)

        finder = EdgeWeightedDirectedCycle(spt)
        self._cycle = finder.cycle()

    # Returns the length of a shortest path from the source vertex s to vertex v.
    # @param  v the destination vertex
    # @return the length of a shortest path from the source vertex s to vertex v;
    #         sys.float_info.max if no such path
    # @throws UnsupportedOperationException if there is a negative cost cycle reachable
    #         from the source vertex s
    # @throws IllegalArgumentException unless 0 <= v < V
    def dist_to(self, v: int) -> float:
        self._validate_vertex(v)
        if self.has_negative_cycle():
            raise UnsupportedOperationException("Negative cost cycle exists")
        return self._distTo[v]

    # Is there a path from the source s to vertex v?
    # @param  v the destination vertex
    # @return true if there is a path from the source vertex
    #         s to vertex v, and false otherwise
    # @throws IllegalArgumentException unless 0 <= v < V
    def has_path_to(self, v: int) -> bool:
        self._validate_vertex(v)
        return self._distTo[v] < sys.float_info.max

    # Returns a shortest path from the source s to vertex v.
    # @param  v the destination vertex
    # @return a shortest path from the source s to vertex v
    #         as an iterable of edges, and None if no such path
    # @throws UnsupportedOperationException if there is a negative cost cycle reachable
    #         from the source vertex s
    # @throws IllegalArgumentException unless 0 <= v < V
    def path_to(self, v: int) -> Stack[DirectedEdge] | None:
        self._validate_vertex(v)
        if self.has_negative_cycle():
            raise UnsupportedOperationException("Negative cost cycle exists")
        if not self.has_path_to(v):
            return None
        path: Stack[DirectedEdge] = Stack()
        e = self._edgeTo[v]
        while e is not None:
            path.push(e)
            e = self._edgeTo[e.from_vertex()]
        return path

    # check optimality conditions: either
    # (i) there exists a negative cycle reacheable from s
    #    or
    # (ii)  for all edges e = v->w:            distTo[w] <= distTo[v] + e.weight()
    # (ii') for all edges e = v->w on the SPT: distTo[w] == distTo[v] + e.weight()
    def _check(self, G: EdgeWeightedDigraph, s: int) -> bool:

        # has a negative cycle
        if self.has_negative_cycle():
            weight = 0.0
            cycle = self.negative_cycle()
            assert cycle is not None
            for e in cycle:
                weight += e.weight()
            if weight >= 0.0:
                print(f"error: weight of negative cycle = {weight}")
                return False

        # no negative cycle reachable from source
        else:
            # check that distTo[v] and edgeTo[v] are consistent
            if self._distTo[s] != 0.0 or self._edgeTo[s] is not None:
                print("distanceTo[s] and edgeTo[s] inconsistent")
                return False

            for v in range(G.V()):
                if v == s:
                    continue
                if self._edgeTo[v] is None and self._distTo[v] != sys.float_info.max:
                    print("distTo[] and edgeTo[] inconsistent")
                    return False

            # check that all edges e = v->w satisfy distTo[w] <= distTo[v] + e.weight()
            for v in range(G.V()):
                for e in G.adj(v):
                    w = e.to_vertex()
                    if self._distTo[v] + e.weight() < self._distTo[w]:
                        print(f"edge {e} not relaxed")
                        return False

            # check that all edges e = v->w on SPT satisfy distTo[w] == distTo[v] + e.weight()
            for w in range(G.V()):
                spt_edge: DirectedEdge | None = self._edgeTo[w]
                if spt_edge is None:
                    continue
                v = spt_edge.from_vertex()
                if w != spt_edge.to_vertex():
                    return False
                if self._distTo[v] + spt_edge.weight() != self._distTo[w]:
                    print(f"edge {spt_edge} on shortest path not tight")
                    return False

        print("Satisfies optimality conditions")
        print()
        return True

    # raise an IllegalArgumentException unless 0 <= v < V
    def _validate_vertex(self, v: int) -> None:
        V = len(self._distTo)
        if v < 0 or v >= V:
            raise IllegalArgumentException(f"vertex {v} is not between 0 and {V - 1}")


def main(args: list[str]) -> None:
    stream = InStream(args[0])
    s = int(args[1])
    G = EdgeWeightedDigraph.from_stream(stream)
    sp = BellmanFordSP(G, s)

    # print negative cycle
    if sp.has_negative_cycle():
        cycle = sp.negative_cycle()
        assert cycle is not None
        for e in cycle:
            print(e)
    # print shortest paths
    else:
        for v in range(G.V()):
            if sp.has_path_to(v):
                print(f"{s} to {v} ({sp.dist_to(v)})  ")
                path = sp.path_to(v)
                assert path is not None
                for e in path:
                    print(f"{e}\t", end="")
                print()
            else:
                print(f"{s} to {v} no path")


if __name__ == "__main__":
    main(sys.argv[1:])

# *  % uv run bellman_ford_sp.py tinyEWDn.txt 0
# *  0 to 0 ( 0.00)
# *  0 to 1 ( 0.93)  0->2  0.26   2->7  0.34   7->3  0.39   3->6  0.52   6->4 -1.25   4->5  0.35   5->1  0.32  # noqa: E501
# *  0 to 2 ( 0.26)  0->2  0.26
# *  0 to 3 ( 0.99)  0->2  0.26   2->7  0.34   7->3  0.39
# *  0 to 4 ( 0.26)  0->2  0.26   2->7  0.34   7->3  0.39   3->6  0.52   6->4 -1.25
# *  0 to 5 ( 0.61)  0->2  0.26   2->7  0.34   7->3  0.39   3->6  0.52   6->4 -1.25   4->5  0.35
# *  0 to 6 ( 1.51)  0->2  0.26   2->7  0.34   7->3  0.39   3->6  0.52
# *  0 to 7 ( 0.60)  0->2  0.26   2->7  0.34
# *
# *  % uv run bellman_ford_sp.py tinyEWDnc.txt 0
# *  4->5  0.35
# *  5->4 -0.66
# *
