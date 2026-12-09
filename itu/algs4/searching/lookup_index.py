# Created for BADS 2018
# See README.md for details
# Python 3
import sys

from itu.algs4.fundamentals.queue import Queue
from itu.algs4.stdlib import stdio

# is this really useful??
try:
    q: Queue[str] = Queue()
    q.enqueue("")
except AttributeError:
    print("ERROR - Could not import itu.algs4 queue")
    sys.exit(1)

# Execution:    uv run lookup_index.py movies.txt "/"
# Dependencies: queue.py stdio.py
# % uv run lookup_index.py aminoI.csv ","
# Serine
#   TCT
#   TCA
#   TCG
#   AGT
#   AGC
# TCG
#   Serine
#
# % uv run lookup_index.py movies.txt "/"
# Bacon, Kevin
#   Animal House (1978)
#   Apollo 13 (1995)
#   Beauty Shop (2005)
#   Diner (1982)
#   Few Good Men, A (1992)
#   Flatliners (1990)
#   Footloose (1984)
#   Friday the 13th (1980)
#   ...
# Tin Men (1987)
#   DeBoy, David
#   Blumenfeld, Alan
#   ...

# The LookupIndex class provides a data-driven client for reading in a
# key-value pairs from a file; then, printing the values corresponding to the
# keys found on standard input. Keys are strings; values are lists of strings.
# The separating delimiter is taken as a command-line argument. This client
# is sometimes known as an inverted index.
if __name__ == "__main__":
    args = sys.argv[1:]
    filename = args[0]
    separator = args[1]
    file = open(filename)
    st: dict[str, Queue[str]] = {}
    ts: dict[str, Queue[str]] = {}

    line = file.readline()
    while line:
        fields = line.split(separator)
        key = fields[0]
        for i in range(1, len(fields)):
            val = fields[i]
            if key not in st:
                st[key] = Queue()
            if val not in ts:
                ts[val] = Queue()
            st[key].enqueue(val)
            ts[val].enqueue(key)
        line = file.readline()
    print("Done indexing")

    # read queries from standard input, one per line
    while not stdio.isEmpty():
        query = stdio.readLine()
        if query in st:
            for vals in st[query]:
                print("  " + vals)
        if query in ts:
            for keys in ts[query]:
                print("  " + keys)

    file.close()
