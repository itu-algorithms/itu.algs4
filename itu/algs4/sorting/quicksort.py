# Created for BADS 2018
# see README.md for details
# Python 3

"""The quicksort module provides methods for sorting an array and selecting the
ith smallest element in an array using quicksort.

For additional documentation, see Section 2.3 of Algorithms, 4th Edition
by Robert Sedgewick and Kevin Wayne.

:original author: Robert Sedgewick and Kevin Wayne
:original java code: https://algs4.cs.princeton.edu/23quicksort/Quick.java.html

"""

from typing import TypeVar

from itu.algs4._types import Comparable
from itu.algs4.stdlib import stdio, stdrandom

T = TypeVar("T", bound=Comparable)


def sort(array: list[T]) -> None:
    """Rearranges the array in ascending order, using the natural order."""
    stdrandom.shuffle(array)
    _sort(array, 0, len(array) - 1)


def _sort(array: list[T], lo: int, hi: int) -> None:
    if hi <= lo:
        return
    j = _partition(array, lo, hi)
    _sort(array, lo, j - 1)
    _sort(array, j + 1, hi)


def _partition(array: list[T], lo: int, hi: int) -> int:
    i = lo
    j = hi + 1
    v = array[lo]
    while True:
        while array[i + 1] < v:
            i += 1
            if i == hi:
                break
        i += 1

        while v < array[j - 1]:
            j -= 1
            if j == lo:
                break
        j -= 1

        if i >= j:
            break

        _exch(array, i, j)

    _exch(array, lo, j)

    return j


def select(array: list[T], k: int) -> T:
    """Rearranges the array so that array[k] contains the kth smalles key;
    array[0] through array[k-1] are less than (or equal to) array[k]; and
    array[k+1] through array[n-1] are greather than (or equal to) array[k]

    :param array: the array
    :param k: the rank of the key
    :return: the key of rank k

    """
    stdrandom.shuffle(array)
    lo = 0
    hi = len(array) - 1
    while hi > lo:
        i = _partition(array, lo, hi)
        if i > k:
            hi = i - 1
        elif i < k:
            lo = i + 1
        else:
            return array[i]
    return array[lo]


def _exch(array: list[T], i: int, j: int) -> None:
    swap = array[i]
    array[i] = array[j]
    array[j] = swap


def is_sorted(array: list[T]) -> bool:
    return _is_sorted(array, 0, len(array) - 1)


def _is_sorted(array: list[T], lo: int, hi: int) -> bool:
    for i in range(lo + 1, hi + 1):
        if array[i] < array[i - 1]:
            return False
    return True


def show(array: list[str]) -> None:
    stdio.write(" ".join(array))


if __name__ == "__main__":
    array = stdio.readAllStrings()
    sort(array)
    assert is_sorted(array)
    show(array)

    # shuffle
    stdrandom.shuffle(array)

    # display results again using select
    print()
    for i in range(0, len(array)):
        ith = str(select(array, i))
        stdio.writeln(ith)
