# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""stdarray.py.

The stdarray module defines functions related to creating, reading, and
writing one- and two-dimensional arrays.

"""

from typing import Any

from itu.algs4.stdlib import stdio

# =======================================================================
# Array creation functions
# =======================================================================


def create1D(length: int, value: Any = None) -> list[Any]:
    """Create and return a 1D array containing length elements, each
    initialized to value."""
    return [value] * length


# -----------------------------------------------------------------------


def create2D(rowCount: int, colCount: int, value: Any = None) -> list[list[Any]]:
    """Create and return a 2D array having rowCount rows and colCount columns,
    with each element initialized to value."""
    return [[value] * colCount for _ in range(rowCount)]


# =======================================================================
# Array writing functions
# =======================================================================


def write1D(a: list[Any]) -> None:
    """Write array a to sys.stdout.

    First write its length. bool objects are written as 0 and 1, not
    False and True.

    """
    length = len(a)
    stdio.writeln(length)
    for i in range(length):
        # stdio.writef('%9.5f ', a[i])
        element = a[i]
        if isinstance(element, bool):
            if element:
                stdio.write(1)
            else:
                stdio.write(0)
        else:
            stdio.write(element)
        stdio.write(" ")
    stdio.writeln()


# -----------------------------------------------------------------------


def write2D(a: list[list[Any]]) -> None:
    """Write two-dimensional array a to sys.stdout.

    First write its dimensions. bool objects are written as 0 and 1, not
    False and True.

    """
    rowCount = len(a)
    colCount = len(a[0])
    stdio.writeln(str(rowCount) + " " + str(colCount))
    for row in range(rowCount):
        for col in range(colCount):
            # stdio.writef('%9.5f ', a[row][col])
            element = a[row][col]
            if isinstance(element, bool):
                if element:
                    stdio.write(1)
                else:
                    stdio.write(0)
            else:
                stdio.write(element)
            stdio.write(" ")
        stdio.writeln()


# =======================================================================
# Array reading functions
# =======================================================================


def readInt1D() -> list[int]:
    """Read from sys.stdin and return an array of integers.

    An integer at the beginning of sys.stdin defines the array's length.

    """
    count = stdio.readInt()
    a: list[int] = [0] * count
    for i in range(count):
        a[i] = stdio.readInt()
    return a


# -----------------------------------------------------------------------


def readInt2D() -> list[list[int]]:
    """Read from sys.stdin and return a two-dimensional array of integers.

    Two integers at the beginning of sys.stdin define the array's
    dimensions.

    """
    rowCount = stdio.readInt()
    colCount = stdio.readInt()
    a: list[list[int]] = [[0] * colCount for _ in range(rowCount)]
    for row in range(rowCount):
        for col in range(colCount):
            a[row][col] = stdio.readInt()
    return a


# -----------------------------------------------------------------------


def readFloat1D() -> list[float]:
    """Read from sys.stdin and return an array of floats.

    An integer at the beginning of sys.stdin defines the array's length.

    """
    count = stdio.readInt()
    a: list[float] = [0.0] * count
    for i in range(count):
        a[i] = stdio.readFloat()
    return a


# -----------------------------------------------------------------------


def readFloat2D() -> list[list[float]]:
    """Read from sys.stdin and return a two-dimensional array of floats.

    Two integers at the beginning of sys.stdin define the array's
    dimensions.

    """
    rowCount = stdio.readInt()
    colCount = stdio.readInt()
    a: list[list[float]] = [[0.0] * colCount for _ in range(rowCount)]
    for row in range(rowCount):
        for col in range(colCount):
            a[row][col] = stdio.readFloat()
    return a


# -----------------------------------------------------------------------


def readBool1D() -> list[bool]:
    """Read from sys.stdin and return an array of booleans.

    An integer at the beginning of sys.stdin defines the array's length.

    """
    count = stdio.readInt()
    a: list[bool] = [False] * count
    for i in range(count):
        a[i] = stdio.readBool()
    return a


# -----------------------------------------------------------------------


def readBool2D() -> list[list[bool]]:
    """Read from sys.stdin and return a two-dimensional array of booleans.

    Two integers at the beginning of sys.stdin define the array's
    dimensions.

    """
    rowCount = stdio.readInt()
    colCount = stdio.readInt()
    a: list[list[bool]] = [[False] * colCount for _ in range(rowCount)]
    for row in range(rowCount):
        for col in range(colCount):
            a[row][col] = stdio.readBool()
    return a


# =======================================================================


def _main() -> None:
    """For testing."""
    write2D(readFloat2D())
    write2D(readBool2D())


if __name__ == "__main__":
    _main()
