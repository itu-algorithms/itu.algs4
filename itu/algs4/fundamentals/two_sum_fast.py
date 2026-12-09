from itertools import pairwise

from itu.algs4.fundamentals import binary_search


class TwoSumFast:
    @staticmethod
    def count(a: list[int]) -> int:
        """Count zero-sum pairs, raising ValueError if any values repeat."""
        a = sorted(a)
        if any(left == right for left, right in pairwise(a)):
            raise ValueError("array contains duplicate integers")
        n = len(a)
        count = 0
        for i in range(n):
            if binary_search.index_of(a, -a[i]) > i:
                count += 1
        return count
