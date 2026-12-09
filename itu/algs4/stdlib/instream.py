# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""instream.py.

The instream module defines the InStream class.

"""

# -----------------------------------------------------------------------

import re
import sys
from typing import Protocol
from urllib import request as urllib


class _StreamProtocol(Protocol):
    def readline(self) -> str | bytes: ...
    def close(self) -> None: ...


# -----------------------------------------------------------------------


class InStream:
    """An InStream object wraps around a text file or sys.stdin, and supports
    reading from that stream.

    Note:  Usually it's a bad idea to mix these three sets of methods:

    -- isEmpty(), readInt(), readFloat(), readBool(), readString()

    -- hasNextLine(), readLine()

    -- readAll(), readAllInts(), readAllFloats(), readAllBools(),
       readAllStrings(), readAllLines()

    Usually it's better to use one set exclusively.

    """

    # -------------------------------------------------------------------

    def __init__(self, fileOrUrl: str | None = None) -> None:
        """Construct self to wrap around a stream.

        The stream can be a file whose name is given as fileOrUrl, a
        resource whose URL is given as fileOrUrl, or sys.stdin by
        default.

        """
        self._buffer = ""
        self._stream: _StreamProtocol | None = None
        self._readingWebPage = False

        if fileOrUrl is None:
            # To change the mode of sys.stdin:
            from itu.algs4.stdlib import stdio  # noqa: F401

            self._stream = sys.stdin
            return

        # Try to open a file, then a URL.
        try:
            self._stream = open(fileOrUrl, encoding="utf-8")
        except OSError:
            try:
                self._stream = urllib.urlopen(fileOrUrl)
                self._readingWebPage = True
            except OSError as e:
                raise OSError("No such file or URL: " + fileOrUrl) from e

    # -------------------------------------------------------------------

    def _readline(self) -> str:
        """Read a line from the stream and return as str.

        Handles decoding bytes from web pages and strings from files.
        """
        assert self._stream is not None
        line = self._stream.readline()
        if self._readingWebPage and isinstance(line, bytes):
            return line.decode("utf-8")
        return str(line)

    # -------------------------------------------------------------------

    def _readRegExp(self, regExp: str) -> str:
        """Discard leading white space characters from the stream wrapped by
        self.

        Then read from the stream and return a string matching regular
        expression regExp.  Raise an EOFError if no non-whitespace
        characters remain in the stream. Raise a ValueError if the next
        characters to be read from the stream do not match regExp.

        """
        if self.isEmpty():
            raise EOFError()
        compiledRegExp = re.compile(r"^\s*" + regExp)
        match = compiledRegExp.search(self._buffer)
        if match is None:
            raise ValueError()
        s = match.group()
        self._buffer = self._buffer[match.end() :]
        return s.lstrip()

    # -------------------------------------------------------------------

    def isEmpty(self) -> bool:
        """Return True iff no non-whitespace characters remain in the stream
        wrapped by self."""
        while self._buffer.strip() == "":
            line = self._readline()
            if line == "":
                return True
            self._buffer += line
        return False

    # -------------------------------------------------------------------

    def readInt(self) -> int:
        """Discard leading white space characters from the stream wrapped by
        self.

        Then read from the stream a sequence of characters comprising an
        integer.  Convert the sequence of characters to an integer, and
        return the integer.  Raise an EOFError if no non-whitespace
        characters remain in the stream.  Raise a ValueError if the next
        characters to be read from the stream cannot comprise an
        integer.

        """
        s = self._readRegExp(r"[-+]?(0[xX][\dA-Fa-f]+|0[0-7]*|\d+)")
        radix = 10
        strLength = len(s)
        if (strLength >= 1) and (s[0:1] == "0"):
            radix = 8
        if (strLength >= 2) and (s[0:2] == "-0"):
            radix = 8
        if (strLength >= 2) and (s[0:2] == "0x"):
            radix = 16
        if (strLength >= 2) and (s[0:2] == "0X"):
            radix = 16
        if (strLength >= 3) and (s[0:3] == "-0x"):
            radix = 16
        if (strLength >= 3) and (s[0:3] == "-0X"):
            radix = 16
        return int(s, radix)

    # -------------------------------------------------------------------

    def readAllInts(self) -> list[int]:
        """Read all remaining strings from the stream wrapped by self, convert
        each to an int, and return those ints in an array.

        Raise a ValueError if any of the strings cannot be converted to
        an int.

        """
        strings = self.readAllStrings()
        ints = []
        for s in strings:
            i = int(s)
            ints.append(i)
        return ints

    # -------------------------------------------------------------------

    def readFloat(self) -> float:
        """Discard leading white space characters from the stream wrapped by
        self.

        Then read from the stream a sequence of characters comprising a
        float.  Convert the sequence of characters to an float, and
        return the float.  Raise an EOFError if no non-whitespace
        characters remain in the stream.  Raise a ValueError if the next
        characters to be read from the stream cannot comprise a float.

        """
        s = self._readRegExp(r"[-+]?(\d+(\.\d*)?|\.\d+)([eE][-+]?\d+)?")
        return float(s)

    # -------------------------------------------------------------------

    def readAllFloats(self) -> list[float]:
        """Read all remaining strings from the stream wrapped by self, convert
        each to a float, and return those floats in an array.

        Raise a ValueError if any of the strings cannot be converted to
        a float.

        """
        strings = self.readAllStrings()
        floats = []
        for s in strings:
            f = float(s)
            floats.append(f)
        return floats

    # -------------------------------------------------------------------

    def readBool(self) -> bool:
        """Discard leading white space characters from the stream wrapped by
        self.

        Then read from the stream a sequence of characters comprising a
        bool.  Convert the sequence of characters to an bool, and return
        the bool.  Raise an EOFError if no non-whitespace characters
        remain in the stream.  Raise a ValueError if the next characters
        to be read from the stream cannot comprise an bool.

        """
        s = self._readRegExp(r"(True)|(False)|1|0")
        if (s == "True") or (s == "1"):
            return True
        return False

    # -----------------------------------------------------------------------

    def readAllBools(self) -> list[bool]:
        """Read all remaining strings from the stream wrapped by self, convert
        each to a bool, and return those bools in an array.

        Raise a ValueError if any of the strings cannot be converted to
        a bool.

        """
        strings = self.readAllStrings()
        bools = []
        for s in strings:
            b = bool(s)
            bools.append(b)
        return bools

    # -------------------------------------------------------------------

    def readString(self) -> str:
        """Discard leading white space characters from the stream wrapped by
        self.

        Then read from the stream a sequence of characters comprising a
        string, and return the string. Raise an EOFError if no non-
        whitespace characters remain in the stream.

        """
        s = self._readRegExp(r"\S+")
        return s

    # -----------------------------------------------------------------------

    def readAllStrings(self) -> list[str]:
        """Read all remaining strings from the stream wrapped by self, and
        return them in an array."""
        strings = []
        while not self.isEmpty():
            s = self.readString()
            strings.append(s)
        return strings

    # -------------------------------------------------------------------

    def hasNextLine(self) -> bool:
        """Return True iff the stream wrapped by self has a next line."""
        if self._buffer != "":
            return True
        else:
            self._buffer = self._readline()
            if self._buffer == "":
                return False
            return True

    # -------------------------------------------------------------------

    def readLine(self) -> str:
        """Read and return as a string the next line of the stream wrapped by
        self.

        Raise an EOFError is there is no next line.

        """
        if not self.hasNextLine():
            raise EOFError()
        s = self._buffer
        self._buffer = ""
        return s.rstrip("\n")

    # -------------------------------------------------------------------

    def readAllLines(self) -> list[str]:
        """Read all remaining lines from the stream wrapped by self, and return
        them as strings in an array."""
        lines = []
        while self.hasNextLine():
            line = self.readLine()
            lines.append(line)
        return lines

    # -------------------------------------------------------------------

    def readAll(self) -> str:
        """Read and return as a string all remaining lines of the stream
        wrapped by self."""
        s = self._buffer
        self._buffer = ""
        while True:
            line = self._readline()
            if line == "":
                break
            s += line
        return s

    # -------------------------------------------------------------------

    def __del__(self) -> None:
        """Close the stream wrapped by self."""
        if self._stream is not None:
            self._stream.close()


# =======================================================================
# For Testing
# =======================================================================


def _main() -> None:
    """For testing.

    The first command-line argument should be the name of the method
    that should be called. The optional second command-line argument
    should be the file or URL to read.

    """

    from itu.algs4.stdlib import stdio

    testId = sys.argv[1]
    if len(sys.argv) > 2:
        inStream = InStream(sys.argv[2])
    else:
        inStream = InStream()

    if testId == "readInt":
        stdio.writeln(inStream.readInt())
    elif testId == "readAllInts":
        stdio.writeln(inStream.readAllInts())
    elif testId == "readFloat":
        stdio.writeln(inStream.readFloat())
    elif testId == "readAllFloats":
        stdio.writeln(inStream.readAllFloats())
    elif testId == "readBool":
        stdio.writeln(inStream.readBool())
    elif testId == "readAllBools":
        stdio.writeln(inStream.readAllBools())
    elif testId == "readString":
        stdio.writeln(inStream.readString())
    elif testId == "readAllStrings":
        stdio.writeln(inStream.readAllStrings())
    elif testId == "readLine":
        stdio.writeln(inStream.readLine())
    elif testId == "readAllLines":
        stdio.writeln(inStream.readAllLines())
    elif testId == "readAll":
        stdio.writeln(inStream.readAll())


if __name__ == "__main__":
    _main()
