# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""stdstats.py.

The stdstats module defines functions related to statistical analysis
and graphical data display.

"""

import math
from typing import Any

# -----------------------------------------------------------------------


def mean(a: list[Any]) -> float:
    """Return the average of the elements of array a."""
    result = sum(a) / float(len(a))
    assert isinstance(result, (int, float))
    return float(result)


# -----------------------------------------------------------------------


def var(a: list[Any]) -> float:
    """Return the sample variance of the elements of array a."""
    mu = mean(a)
    total = 0.0
    for x in a:
        total += (x - mu) * (x - mu)
    return total / (float(len(a)) - 1.0)


# -----------------------------------------------------------------------


def stddev(a: list[Any]) -> float:
    """Return the standard deviation of the elements of array a."""
    return math.sqrt(var(a))


# -----------------------------------------------------------------------


def median(a: list[Any]) -> float:
    """Return the median of the elements of array a."""
    b: list[Any] = list(a)
    b.sort()
    length = len(b)
    if length % 2 == 1:
        return float(b[length // 2])
    else:
        return float(b[length // 2 - 1] + b[length // 2]) / 2.0


# -----------------------------------------------------------------------


def plotPoints(a: list[Any]) -> None:
    """Plot the elements of array a as points."""
    from itu.algs4.stdlib import stddraw

    n = len(a)
    stddraw.setXscale(-1, n)
    stddraw.setPenRadius(1.0 / (3.0 * n))
    for i in range(n):
        stddraw.point(i, a[i])


# -----------------------------------------------------------------------


def plotLines(a: list[Any]) -> None:
    """Plot the elements of array a as line end-points."""
    from itu.algs4.stdlib import stddraw

    n = len(a)
    stddraw.setXscale(-1, n)
    stddraw.setPenRadius(0.0)
    for i in range(1, n):
        stddraw.line(i - 1, a[i - 1], i, a[i])


# -----------------------------------------------------------------------


def plotBars(a: list[Any]) -> None:
    """Plot the elements of array a as bars."""
    from itu.algs4.stdlib import stddraw

    n = len(a)
    stddraw.setXscale(-1, n)
    for i in range(n):
        stddraw.filledRectangle(i - 0.25, 0.0, 0.5, a[i])


# -----------------------------------------------------------------------


def _main() -> None:
    """For testing:"""
    from itu.algs4.stdlib import stdarray, stdio

    a = stdarray.readFloat1D()
    stdio.writef("      mean %7.3f\n", mean(a))
    stdio.writef("   std dev %7.3f\n", stddev(a))
    stdio.writef("    median %7.3f\n", median(a))


if __name__ == "__main__":
    _main()
