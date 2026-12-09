# Created for BADS 2018
# See README.md for details
# Python 3

"""This module provides functions for sorting arrays of strings using msd sort.

For additional documentation, see Section 5.1 of Algorithms, 4th Edition
by Robert Sedgewick and Kevin Wayne.

"""

cutoff = 15


# compare characters at position d onwards
def _less(a: str, b: str, d: int) -> bool:
    return a[d:] < b[d:]


# insertion sort a[lo..hi], starting at dth character
def _insertion(a: list[str], lo: int, hi: int, d: int) -> None:
    for i in range(lo, hi + 1):
        j = i
        while j > lo and _less(a[j], a[j - 1], d):
            a[j], a[j - 1] = a[j - 1], a[j]
            j -= 1


def _char_at(word: str, d: int) -> int:
    return ord(word[d]) if d < len(word) else -1


# sort from a[lo] to a[hi], starting at the dth character
def _sort(a: list[str], lo: int, hi: int, d: int, aux: list[str | None], radix: int) -> None:
    if hi <= lo + cutoff:
        _insertion(a, lo, hi, d)
        return

    # compute frequency counts
    count = [0] * (radix + 2)
    for i in range(lo, hi + 1):
        ch = _char_at(a[i], d)
        count[ch + 2] += 1

    # compute cumulates
    for r in range(radix + 1):
        count[r + 1] += count[r]

    # move data
    for i in range(lo, hi + 1):
        ch = _char_at(a[i], d)
        aux[count[ch + 1]] = a[i]
        count[ch + 1] += 1

    # copy back
    for i in range(lo, hi + 1):
        val = aux[i - lo]
        assert val is not None
        a[i] = val

    # recursively sort for each character (excludes sentinel -1)
    for r in range(radix):
        _sort(a, lo + count[r], lo + count[r + 1] - 1, d + 1, aux, radix)


def sort(a: list[str], radix: int = 256) -> None:
    """Rearranges the array of strings in ascending lexicographic order.

    :param a: the array to be sorted
    :param radix: alphabet size, one greater than the largest supported code point

    """
    n = len(a)
    aux: list[str | None] = [None] * n
    _sort(a, 0, n - 1, 0, aux, radix)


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
