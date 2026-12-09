# Created for BADS 2018
# see README.md for details
# This is python3

from typing import Generic, TypeVar, overload

from itu.algs4._types import _OMITTED_BOUND, Comparable, _OmittedBound
from itu.algs4.fundamentals.queue import Queue

K = TypeVar("K", bound=Comparable)
V = TypeVar("V")


class BinarySearchST(Generic[K, V]):
    """The BST class represents an ordered symbol table of generic key-value
    pairs. It supports the usual put, get, contains, delete, size, and is-empty
    methods. It also provides ordered methods for finding the minimum, maximum,
    floor, select, and ceiling. It also provides a keys method for iterating
    over all of the keys. A symbol table implements the associative array
    abstraction: when associating a value with a key that is already in the
    symbol table, the convention is to replace the old value with the new
    value. Unlike java.util.Map, this class uses the convention that values
    cannot be None—setting the value associated with a key to None is
    equivalent to deleting the key from the symbol table.

    This implementation uses a sorted array. It requires that the key
    type implements the Comparable interface and calls the compareTo()
    and method to compare two keys. It does not call either equals() or
    hashCode(). The put and remove operations each take linear time in
    the worst case the contains, ceiling, floor, and rank operations
    take logarithmic time the size, is-empty, minimum, maximum, and
    select operations take constant time. Construction takes constant
    time.

    """

    _INIT_CAPACITY = 2

    def __init__(self, capacity: int = _INIT_CAPACITY) -> None:
        """Initializes an empty symbol table with the specified initial
        capacity.

        :param capacity: the maximum capacity

        """
        self._keys: list[K | None] = [None] * capacity
        self._vals: list[V | None] = [None] * capacity
        self._n = 0

    def _resize(self, capacity: int) -> None:
        # resize the underlying "arrays"
        assert capacity >= self._n
        tempk: list[K | None] = [None] * capacity
        tempv: list[V | None] = [None] * capacity
        for i in range(self._n):
            tempk[i] = self._keys[i]
            tempv[i] = self._vals[i]

        self._vals = tempv
        self._keys = tempk

    def size(self) -> int:
        """Returns the number of key-value pairs in this symbol table.

        :returns: the number of key-value pairs in this symbol table

        """
        return self._n

    def __len__(self) -> int:
        return self.size()

    def is_empty(self) -> bool:
        """Returns True if this symbol table is empty.

        :returns: True if this symbol table is empty
                False otherwise

        """
        return self.size() == 0

    def contains(self, key: K) -> bool:
        """Does this symbol table contain the given key?

        :param key: the key
        :returns:  True if this symbol table contains  key and
                False otherwise
        :raises ValueError: if  key is  None

        """
        if key is None:
            raise ValueError("argument to contains() is None")
        return self.get(key) is not None

    def get(self, key: K) -> V | None:
        """Returns the value associated with the given key in this symbol
        table.

        :param key: the key
        :returns: the value associated with the given key if the key is in the symbol table
            and None if the key is not in the symbol table
        :raises ValueError: if key is None

        """
        if key is None:
            raise ValueError("argument to get() is None")
        if self.is_empty():
            return None
        i = self.rank(key)
        if i < self._n and self._keys[i] == key:
            return self._vals[i]
        return None

    def rank(self, key: K) -> int:
        """Returns the number of keys in this symbol table strictly less than
        key.

        :param key: the key
        :returns: the number of keys in the symbol table strictly less than  key
        :raises ValueError: if  key is  None

        """
        if key is None:
            raise ValueError("argument to rank() is None")

        lo = 0
        hi = self._n - 1
        while lo <= hi:
            mid = int(lo + (hi - lo) / 2)
            mid_key = self._keys[mid]
            assert mid_key is not None
            if key < mid_key:
                hi = mid - 1
            elif mid_key < key:
                lo = mid + 1
            else:
                return mid
        return lo

    def put(self, key: K, val: V) -> None:
        """Inserts the specified key-value pair into the symbol table,
        overwriting the old value with the new value if the symbol table
        already contains the specified key. Deletes the specified key (and its
        associated value) from this symbol table if the specified value is
        None.

        :param key: the key
        :param val: the value
        :raises ValueError: if  key is None

        """
        if key is None:
            raise ValueError("first argument to put() is None")

        if val is None:
            self.delete(key)
            return

        i = self.rank(key)

        # key is already in table
        if i < self._n and self._keys[i] == key:
            self._vals[i] = val
            return

        # insert new key-value pair
        if self._n == len(self._keys):
            self._resize(2 * len(self._keys))

        j = self._n
        while j > i:
            self._keys[j] = self._keys[j - 1]
            self._vals[j] = self._vals[j - 1]
            j -= 1

        self._keys[i] = key
        self._vals[i] = val
        self._n += 1

        assert self._check()

    def delete(self, key: K) -> None:
        """Removes the specified key and associated value from this symbol
        table (if the key is in the symbol table).

        :param key: the key
        :raises ValueError: if  key is  None

        """
        if key is None:
            raise ValueError("argument to delete() is None")
        if self.is_empty():
            return

        # compute rank
        i = self.rank(key)
        n = self._n

        # key not in table
        if i == n or self._keys[i] != key:
            return

        j = i
        while j < self._n - 1:
            self._keys[j] = self._keys[j + 1]
            self._vals[j] = self._vals[j + 1]
            j += 1

        self._n -= 1
        n = self._n
        self._keys[n] = None  # to avoid loitering
        self._vals[n] = None

        # resize if 1/4 full
        if n > 0 and n == len(self._keys) // 4:
            self._resize(len(self._keys) // 2)

        assert self._check()

    def deleteMin(self) -> None:
        """Removes the smallest key and associated value from this symbol
        table.

        :raises ValueError: if the symbol table is empty

        """
        if self.is_empty():
            raise ValueError("Symbol table underflow error")
        self.delete(self.min())

    def deleteMax(self) -> None:
        """Removes the largest key and associated value from this symbol table.

        :raises ValueError: if the symbol table is empty

        """
        if self.is_empty():
            raise ValueError("Symbol table underflow error")
        self.delete(self.max())

    # *************************************************************************
    #                    Ordered symbol table methods.
    # *************************************************************************

    def min(self) -> K:
        """Returns the smallest key in this symbol table.

        :returns: the smallest key in this symbol table
        :raises ValueError: if this symbol table is empty

        """
        if self.is_empty():
            raise ValueError("called min() with empty symbol table")
        result = self._keys[0]
        assert result is not None
        return result

    def max(self) -> K:
        """Returns the largest key in this symbol table.

        :returns: the largest key in this symbol table
        :raises ValueError: if this symbol table is empty

        """
        if self.is_empty():
            raise ValueError("called max() with empty symbol table")
        result = self._keys[self._n - 1]
        assert result is not None
        return result

    def select(self, k: int) -> K:
        """Return the kth smallest key in this symbol table.

        :param k: the order statistic
        :returns: the  kth smallest key in this symbol table
        :raises ValueError: unless k is between 0 and n-1

        """
        if k < 0 or k >= self.size():
            raise ValueError(f"called select() with invalid argument: {k}")

        result = self._keys[k]
        assert result is not None
        return result

    def floor(self, key: K) -> K | None:
        """Returns the largest key in this symbol table less than or equal to
        key.

        :param key: the key
        :returns: the largest key in this symbol table less than or equal to  key
        :raises ValueError: if there is no such key
        :raises ValueError: if  key is  None

        """
        if key is None:
            raise ValueError("argument to floor() is None")
        i = self.rank(key)
        if i < self._n and key == self._keys[i]:
            result = self._keys[i]
            assert result is not None
            return result
        if i == 0:
            return None
        else:
            result = self._keys[i - 1]
            assert result is not None
            return result

    def ceiling(self, key: K) -> K | None:
        """Returns the smallest key in this symbol table greater than or equal
        to key.

        :param key: the key
        :returns: the smallest key in this symbol table greater than or equal to key
        :raises ValueError: if there is no such key
        :raises ValueError: if key is None

        """
        if key is None:
            raise ValueError("argument to ceiling() is None")
        i = self.rank(key)
        if i == self._n:
            return None
        else:
            result = self._keys[i]
            assert result is not None
            return result

    def size_between(self, lo: K, hi: K) -> int:
        """Returns the number of keys in this symbol table in the specified
        range.

        :param lo: minimum endpoint
        :param hi: maximum endpoint
        :returns: the number of keys in this symbol table between lo
            (inclusive) and  hi (inclusive)
        :raises ValueError: if either lo or hi is None

        """
        if lo is None:
            raise ValueError("first argument to size() is None")
        if hi is None:
            raise ValueError("second argument to size() is None")

        if lo > hi:
            return 0
        if self.contains(hi):
            return self.rank(hi) - self.rank(lo) + 1
        else:
            return self.rank(hi) - self.rank(lo)

    @overload
    def keys(self) -> Queue[K]: ...

    @overload
    def keys(self, lo: K, hi: K) -> Queue[K]: ...

    def keys(
        self, lo: K | _OmittedBound = _OMITTED_BOUND, hi: K | _OmittedBound = _OMITTED_BOUND
    ) -> Queue[K]:
        """Returns keys in ascending order, optionally between inclusive bounds.

        :param lo: minimum endpoint
        :param hi: maximum endpoint
        :raises TypeError: if only one endpoint is supplied
        :raises ValueError: if either endpoint is None
        """
        if isinstance(lo, _OmittedBound) and isinstance(hi, _OmittedBound):
            if self.is_empty():
                return Queue()
            return self.keys(self.min(), self.max())
        if isinstance(lo, _OmittedBound) or isinstance(hi, _OmittedBound):
            raise TypeError("keys() requires either zero or two bounds")
        if lo is None:
            raise ValueError("first argument to keys() is None")
        if hi is None:
            raise ValueError("second argument to keys() is None")

        queue: Queue[K] = Queue()
        if lo > hi:
            return queue

        i = self.rank(lo)
        end = self.rank(hi)
        while i < end:
            key = self._keys[i]
            assert key is not None
            queue.enqueue(key)
            i += 1

        if self.contains(hi):
            key = self._keys[self.rank(hi)]
            assert key is not None
            queue.enqueue(key)
        return queue

    # *************************************************************************
    #                    Check internal invariants.
    # *************************************************************************

    def _check(self) -> bool:
        return self._is_sorted() and self._rank_check()

    def _is_sorted(self) -> bool:
        # are the items in the array in ascending order?
        i = 1
        while i < self.size():
            key_i = self._keys[i]
            key_i_minus_1 = self._keys[i - 1]
            assert key_i is not None and key_i_minus_1 is not None
            if key_i < key_i_minus_1:
                return False
            i += 1
        return True

    def _rank_check(self) -> bool:
        # check that rank(select(i)) = i
        for i in range(self.size()):
            if i != self.rank(self.select(i)):
                return False
        for i in range(self.size()):
            key = self._keys[i]
            assert key is not None
            if key != self.select(self.rank(key)):
                return False
        return True


if __name__ == "__main__":
    from itu.algs4.stdlib import stdio

    st: BinarySearchST[str, int] = BinarySearchST()
    i = 0
    while not stdio.isEmpty():
        key = stdio.readString()
        st.put(key, i)
        i += 1

    for s in st.keys():
        val = st.get(s)
        assert val is not None
        stdio.writef("%s %i\n", s, val)
