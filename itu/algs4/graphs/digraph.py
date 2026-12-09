# Created for BADS 2018
# See README.md for details
# Python 3

"""This module implements the directed graph data structure described in
Algorithms, 4th Edition by Robert Sedgewick and Kevin Wayne.

For more information, see chapter 4.2 of the book.

"""

from __future__ import annotations

import sys

from itu.algs4.fundamentals.bag import Bag
from itu.algs4.fundamentals.stack import Stack
from itu.algs4.stdlib.instream import InStream


class Digraph:
    """The Graph class represents an undirected graph of vertices.

    named 0 through V - 1.
    It supports the following two primary operations: add an edge to the graph,
    iterate over all of the vertices adjacent to a vertex. It also provides
    methods for returning the number of vertices V and the number
    of edges E. Parallel edges and self-loops are permitted.
    By convention, a self-loop v-v appears in the
    adjacency list of v twice and contributes two to the degree
    of v.

    This implementation uses an adjacency-lists representation, which
    is a vertex-indexed array of Bag objects.
    All operations take constant time (in the worst case) except
    iterating over the vertices adjacent to a given vertex, which takes
    time proportional to the number of such vertices.

    """

    def __init__(self, V: int) -> None:
        """Initializes an empty graph with V vertices and 0 edges. param V the
        number of vertices.

        :param V: number of vertices
        :raises: ValueError if V < 0

        """
        if V < 0:
            raise ValueError("Number of vertices must be nonnegative")
        self._V = V  # number of vertices
        self._E = 0  # number of edges
        self._adj: list[Bag[int]] = []  # adjacency lists

        for _ in range(V):
            self._adj.append(Bag())  # Initialize all lists to empty bags.

    @staticmethod
    def from_stream(stream: InStream) -> Digraph:
        """Initializes a graph from the specified input stream. The format is
        the number of vertices V, followed by the number of edges E, followed
        by E pairs of vertices, with each entry separated by whitespace.

        :param stream: the input stream
        :returns: new graph from stream
        :raises ValueError: if the endpoints of any edge are not in prescribed range
        :raises ValueError: if the number of vertices or edges is negative
        :raises ValueError: if the input stream is in the wrong format

        """
        V = stream.readInt()  # read V
        if V < 0:
            raise ValueError("Number of vertices must be nonnegative")
        g = Digraph(V)  # construct this graph
        E = stream.readInt()  # read E
        if E < 0:
            raise ValueError("Number of edges in a Graph must be nonnegative")
        for _ in range(E):
            # Add an edge
            v = stream.readInt()  # read a vertex,
            w = stream.readInt()  # read another vertex,
            g._validateVertex(v)
            g._validateVertex(w)
            g.add_edge(v, w)  # and add edge connecting them.
        return g

    @staticmethod
    def from_graph(G: Digraph) -> Digraph:
        """Initializes a new graph that is a deep copy of G.

        :param G: the graph to copy
        :returns: copy of G

        """
        g = Digraph(G.V())
        g._E = G.E()
        for v in range(G.V()):
            # reverse so that adjacency list is in same order as original
            reverse: Stack[int] = Stack()
            for w in G._adj[v]:
                reverse.push(w)
            for w in reverse:
                g._adj[v].add(w)
        return g

    def V(self) -> int:
        """Returns the number of vertices in this graph.

        :returns: the number of vertices in this graph.

        """
        return self._V

    def E(self) -> int:
        """Returns the number of edges in this graph.

        :returns: the number of edges in this graph.

        """
        return self._E

    def _validateVertex(self, v: int) -> None:
        # throw a ValueError unless 0 <= v < V
        if v < 0 or v >= self._V:
            raise ValueError(f"vertex {v} is not between 0 and {self._V}")

    def add_edge(self, v: int, w: int) -> None:
        """Adds the directed edge from v to w to this graph.

        :param v: one vertex in the edge
        :param w: the other vertex in the edge
        :raises ValueError: unless both 0 <= v < V and 0 <= w < V

        """
        self._validateVertex(v)
        self._validateVertex(w)
        self._adj[v].add(w)  # add w to v's list
        self._E += 1

    def adj(self, v: int) -> Bag[int]:
        """Returns the vertices adjacent to vertex v.

        :param v: the vertex
        :returns: the vertices adjacent to vertex v, as an iterable
        :raises ValueError: unless  0 <= v < V

        """
        self._validateVertex(v)
        return self._adj[v]

    def degree(self, v: int) -> int:
        """Returns the degree of vertex v.

        :param v: the vertex
        :returns: the degree of vertex v
        :raises ValueError:  unless 0 <= v < V

        """
        self._validateVertex(v)
        return self._adj[v].size()

    def reverse(self) -> Digraph:
        """Returns the reverse of the digraph.

        :returns: the reverse of the digraph

        """
        rev = Digraph(self._V)
        for v in range(self._V):
            for w in self.adj(v):
                rev.add_edge(w, v)
        return rev

    def __repr__(self) -> str:
        """Returns a string representation of this graph.

        :returns: the number of vertices V, followed by the number of edges E,
                    followed by the V adjacency lists

        """
        s = [f"{self._V} vertices, {self._E} edges\n"]
        for v in range(self._V):
            s.append(f"{v} : ")
            for w in self._adj[v]:
                s.append(f"{w} ")
            s.append("\n")

        return "".join(s)


if __name__ == "__main__":
    # Create stream from file or the standard input,
    # depending on whether a file name was passed.
    stream = sys.argv[1] if len(sys.argv) > 1 else None

    d = Digraph.from_stream(InStream(stream))
    print(d)
