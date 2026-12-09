# code based on https://introcs.cs.princeton.edu/python/code/stdlib-python.zip
# as downloaded in dec 2017

"""outstream.py.

The outstream module defines the OutStream class.

"""

import sys
from typing import Any

# -----------------------------------------------------------------------


class OutStream:
    """An OutStream object wraps around a text file or sys.stdout, and supports
    writing to that stream."""

    # -------------------------------------------------------------------

    def __init__(self, f: str | None = None) -> None:
        """Construct self to wrap around a stream.

        If f is provided, then the stream is a file of that name.
        Otherwise the stream is standard output.

        """
        if f is None:
            self._stream = sys.stdout
        else:
            self._stream = open(f, "w", encoding="utf-8")

    # -------------------------------------------------------------------

    def writeln(self, x: Any = "") -> None:
        """Write x and an end-of-line mark to the stream wrapped by self."""
        x_str = str(x)
        self._stream.write(x_str)
        self._stream.write("\n")
        self._stream.flush()

    # -------------------------------------------------------------------

    def write(self, x: Any = "") -> None:
        """Write x to the stream wrapped by self."""
        x_str = str(x)
        self._stream.write(x_str)
        self._stream.flush()

    # -------------------------------------------------------------------

    def writef(self, fmt: str, *args: Any) -> None:
        """Write each element of args to the stream wrapped by self.

        Use the format specified by string fmt.

        """
        x = fmt % args
        self._stream.write(x)
        self._stream.flush()

    # -------------------------------------------------------------------

    def __del__(self) -> None:
        """Close the stream wrapped by self."""
        self._stream.close()
