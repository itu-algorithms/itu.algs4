# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""stdio.py.

The stdio module supports reading from standard input and writing to
sys.stdout.

Note:  Usually it's a bad idea to mix these three sets of reading
functions:

-- isEmpty(), readInt(), readFloat(), readBool(), readString()

-- hasNextLine(), readLine()

-- readAll(), readAllInts(), readAllFloats(), readAllBools(),
   readAllStrings(), readAllLines()

Usually it's better to use one set exclusively.

"""

import re
import sys

from itu.algs4.stdlib._int_token import parse_int_token

# -----------------------------------------------------------------------

# Change sys.stdin so it provides universal newline support.

sys.stdin = open(sys.stdin.fileno(), newline=None)

# =======================================================================
# print to stderr
# from https://stackoverflow.com/questions/5574702/how-to-print-to-stderr-in-python#14981125
# =======================================================================


def eprint(
    *args: object,
    sep: str | None = " ",
    end: str | None = "\n",
    flush: bool = False,
) -> None:
    print(*args, file=sys.stderr, sep=sep, end=end, flush=flush)


# =======================================================================
# Writing functions
# =======================================================================


def writeln(x: object = "") -> None:
    """Write x and an end-of-line mark to standard output."""
    x = str(x)
    sys.stdout.write(x)
    sys.stdout.write("\n")
    sys.stdout.flush()


# -----------------------------------------------------------------------


def write(x: object = "") -> None:
    """Write x to standard output."""
    x = str(x)
    sys.stdout.write(x)
    sys.stdout.flush()


# -----------------------------------------------------------------------


def writef(fmt: str, *args: object) -> None:
    """Write each element of args to standard output.

    Use the format specified by string fmt.

    """
    x = fmt % args
    sys.stdout.write(x)
    sys.stdout.flush()


# =======================================================================
# Reading functions
# =======================================================================

_buffer = ""

# -----------------------------------------------------------------------


def _readRegExp(regExp: str) -> str:
    """Discard leading white space characters from standard input.

    Then read from standard input and return a string matching regular
    expression regExp.  Raise an EOFError if no non-whitespace
    characters remain in standard input.  Raise a ValueError if the next
    characters to be read from standard input do not match 'regExp'.

    """
    global _buffer
    if isEmpty():
        raise EOFError()
    compiledRegExp = re.compile(r"^\s*" + regExp)
    match = compiledRegExp.search(_buffer)
    if match is None:
        raise ValueError()
    s = match.group()
    _buffer = _buffer[match.end() :]
    return s.lstrip()


# -----------------------------------------------------------------------


def isEmpty() -> bool:
    """Return True if no non-whitespace characters remain in standard input.

    Otherwise return False.

    """
    global _buffer
    while _buffer.strip() == "":
        line = sys.stdin.readline()
        if line == "":
            return True
        _buffer += line
    return False


# -----------------------------------------------------------------------


def readInt() -> int:
    """Read the next whitespace-delimited token as a signed 32-bit decimal integer.

    Accept US-style thousands separators. Raise EOFError if no token remains
    or ValueError if the token is invalid or outside the 32-bit range.
    """
    return parse_int_token(readString())


# -----------------------------------------------------------------------


def readAllInts() -> list[int]:
    """Read all remaining strings from standard input, convert each to an int,
    and return those ints in an array.

    Raise a ValueError if any of the strings cannot be converted to an
    int.

    """
    strings = readAllStrings()
    ints = []
    for s in strings:
        i = int(s)
        ints.append(i)
    return ints


# -----------------------------------------------------------------------


def readFloat() -> float:
    """Discard leading white space characters from standard input.

    Then read from standard input a sequence of characters comprising a
    float. Convert the sequence of characters to a float, and return the
    float.  Raise an EOFError if no non-whitespace characters remain in
    standard input. Raise a ValueError if the next characters to be read
    from standard input cannot comprise a float.

    """
    s = _readRegExp(r"[-+]?(\d+(\.\d*)?|\.\d+)([eE][-+]?\d+)?")
    return float(s)


# -----------------------------------------------------------------------


def readAllFloats() -> list[float]:
    """Read all remaining strings from standard input, convert each to a float,
    and return those floats in an array.

    Raise a ValueError if any of the strings cannot be converted to a
    float.

    """
    strings = readAllStrings()
    floats = []
    for s in strings:
        f = float(s)
        floats.append(f)
    return floats


# -----------------------------------------------------------------------


def readBool() -> bool:
    """Discard leading white space characters from standard input. Then read
    from standard input a sequence of characters comprising a bool. Convert the
    sequence of characters to a bool, and return the bool.  Raise an EOFError
    if no non-whitespace characters remain in standard input. Raise a
    ValueError if the next characters to be read from standard input cannot
    comprise a bool.

    These character sequences can comprise a bool:
    -- True
    -- False
    -- 1 (means true)
    -- 0 (means false)

    """
    s = _readRegExp(r"(True)|(False)|1|0")
    if (s == "True") or (s == "1"):
        return True
    return False


# -----------------------------------------------------------------------


def readAllBools() -> list[bool]:
    """Read all remaining strings from standard input, convert each to a bool,
    and return those bools in an array.

    Raise a ValueError if any of the strings cannot be converted to a
    bool.

    """
    strings = readAllStrings()
    bools = []
    for s in strings:
        b = bool(s)
        bools.append(b)
    return bools


# -----------------------------------------------------------------------


def readString() -> str:
    """Discard leading white space characters from standard input.

    Then read from standard input a sequence of characters comprising a
    string, and return the string. Raise an EOFError if no non-
    whitespace characters remain in standard input.

    """
    s = _readRegExp(r"\S+")
    return s


# -----------------------------------------------------------------------


def readAllStrings() -> list[str]:
    """Read all remaining strings from standard input, and return them in an
    array."""
    strings = []
    while not isEmpty():
        s = readString()
        strings.append(s)
    return strings


# -----------------------------------------------------------------------


def hasNextLine() -> bool:
    """Return True if standard input has a next line.

    Otherwise return False.

    """
    global _buffer
    if _buffer != "":
        return True
    else:
        _buffer = sys.stdin.readline()
        if _buffer == "":
            return False
        return True


# -----------------------------------------------------------------------


def readLine() -> str:
    """Read and return as a string the next line of standard input.

    Raise an EOFError is there is no next line.

    """
    global _buffer
    if not hasNextLine():
        raise EOFError()
    s = _buffer
    _buffer = ""
    return s.rstrip("\n")


# -----------------------------------------------------------------------


def readAllLines() -> list[str]:
    """Read all remaining lines from standard input, and return them as strings
    in an array."""
    lines = []
    while hasNextLine():
        line = readLine()
        lines.append(line)
    return lines


# -----------------------------------------------------------------------


def readAll() -> str:
    """Read and return as a string all remaining lines of standard input."""
    global _buffer
    s = _buffer
    _buffer = ""
    for line in sys.stdin:
        s += line
    return s


# =======================================================================
# For Testing
# =======================================================================


def _testWrite() -> None:
    writeln()
    writeln("string")
    writeln(123456)
    writeln(123.456)
    writeln(True)
    write()
    write("string")
    write(123456)
    write(123.456)
    write(True)
    writeln()
    writef("<%s> <%8d> <%14.8f>\n", "string", 123456, 123.456)
    writef("formatstring\n")


# -----------------------------------------------------------------------


def _main() -> None:
    """For testing.

    The command-line argument should be the name of the function that
    should be called.

    """

    map = {
        "readInt": readInt,
        "readAllInts": readAllInts,
        "readFloat": readFloat,
        "readAllFloats": readAllFloats,
        "readBool": readBool,
        "readAllBools": readAllBools,
        "readString": readString,
        "readAllStrings": readAllStrings,
        "readLine": readLine,
        "readAllLines": readAllLines,
        "readAll": readAll,
    }

    testId = sys.argv[1]

    if testId == "write":
        _testWrite()
    else:
        writeln(map[testId]())


if __name__ == "__main__":
    _main()
