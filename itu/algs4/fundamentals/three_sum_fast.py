from itertools import pairwise

from itu.algs4.fundamentals import binary_search


class ThreeSumFast:
    @staticmethod
    def count(a: list[int]) -> int:
        """Count zero-sum triples, raising ValueError if any values repeat."""
        a.sort()
        if any(left == right for left, right in pairwise(a)):
            raise ValueError("array contains duplicate integers")
        n = len(a)
        count = 0
        for i in range(n):
            for j in range(i + 1, n):
                if binary_search.index_of(a, -a[i] - a[j]) > j:
                    count += 1
        return count
