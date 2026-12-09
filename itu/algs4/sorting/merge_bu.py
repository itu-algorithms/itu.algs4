from typing import TypeVar

from itu.algs4._types import Comparable

T = TypeVar("T", bound=Comparable)

# Created for BADS 2018
# See README.md for details
# Python 3

"""This module provides functions for sorting an array using bottom-up
mergesort.

For additional documentation, see Section 2.1 of Algorithms, 4th Edition
by Robert Sedgewick and Kevin Wayne.

"""
#  Sorts a sequence of strings from standard input using mergesort


def _is_sorted(a: list[T], lo: int = 0, hi: int | None = None) -> bool:
    # If hi is not specified, use whole array
    if hi is None:
        hi = len(a)

    # check if sublist is sorted
    for i in range(lo + 1, hi):
        if a[i] < a[i - 1]:
            return False
    return True


def _merge(a: list[T], aux: list[T], lo: int, mid: int, hi: int) -> None:
    # copy to aux[]
    for k in range(lo, hi + 1):
        aux[k] = a[k]

    # merge back to a[]
    i, j = lo, mid + 1
    for k in range(lo, hi + 1):
        if i > mid:
            a[k] = aux[j]
            j += 1
        elif j > hi:
            a[k] = aux[i]
            i += 1
        elif aux[j] < aux[i]:
            a[k] = aux[j]
            j += 1
        else:
            a[k] = aux[i]
            i += 1


def sort(a: list[T]) -> None:
    """Rearranges the array in ascending order, using the natural order.

    :param a: the array to be sorted

    """
    n = len(a)
    if n == 0:
        return
    aux: list[T] = list(a)

    length = 1
    while length < n:
        lo = 0
        while lo < n - length:
            mid = lo + length - 1
            hi = min(mid + length, n - 1)
            _merge(a, aux, lo, mid, hi)
            lo += 2 * length
        length *= 2

    assert _is_sorted(a)


# Reads in a sequence of strings from standard input or a file
# supplied as argument to the program; mergesorts them;
# and prints them to standard output in ascending order.
if __name__ == "__main__":
    import sys

    from itu.algs4.stdlib import stdio

    if len(sys.argv) > 1:
        try:
            sys.stdin = open(sys.argv[1])
        except OSError:
            print("File not found, using standard input instead")

    a = stdio.readAllStrings()
    sort(a)
    for elem in a:
        print(elem)
