# Created for BADS 2018
# See README.md for details
# Python 3
import sys

from itu.algs4.stdlib import stdio

#  Execution:    uv run file_index.py file1.txt file2.txt file3.txt ...
#
#  % uv run file_index.py ex*.txt
#  age
#   ex3.txt
#   ex4.txt
# best
#   ex1.txt
# was
#   ex1.txt
#   ex2.txt
#   ex3.txt
#   ex4.txt
#
#  % uv run file_index.py *.txt
#
#  % uv run file_index.py *.py


"""
 *  The {@code FileIndex} class provides a client for indexing a set of files,
 *  specified as command-line arguments. It takes queries from standard input
 *  and prints each file that contains the given query.
"""

# key = word, value = set of files containing that word
if __name__ == "__main__":
    st: dict[str, set[str]] = {}
    args = sys.argv[1:]

    # create inverted index of all files
    print("Indexing files")
    for filename in args:
        print("  " + filename)
        file = open(filename)
        for line in file.readlines():
            for word in line.split():
                if word not in st:
                    st[word] = set()
                st[word].add(filename)

    # read queries from standard input, one per line
    while not stdio.isEmpty():
        query = stdio.readString()
        if query in st:
            for filename in st[query]:
                print(" " + filename)
