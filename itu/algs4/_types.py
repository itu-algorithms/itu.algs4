from typing import Any, Protocol


class Comparable(Protocol):
    """Protocol for types that support comparison operations.

    Any type that implements these comparison methods can be compared and used
    in sorted contexts. This includes builtin types (str, int, float) and custom
    classes that implement these methods.
    """

    def __lt__(self, other: Any, /) -> bool:
        """Return True if self is less than other."""
        ...

    def __le__(self, other: Any, /) -> bool:
        """Return True if self is less than or equal to other."""
        ...

    def __gt__(self, other: Any, /) -> bool:
        """Return True if self is greater than other."""
        ...

    def __ge__(self, other: Any, /) -> bool:
        """Return True if self is greater than or equal to other."""
        ...


class _OmittedBound:
    """Distinguish a missing range bound from an explicit None."""


_OMITTED_BOUND = _OmittedBound()
