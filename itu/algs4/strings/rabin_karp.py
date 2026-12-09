# Created for BADS 2018
# See README.md for details
# This is python3
import math
import random


def _rabin_miller(n: int) -> bool:
    s = n - 1
    t = 0
    while s & 1 == 0:
        s = int(s / 2)
        t += 1
    k = 0
    while k < 128:
        a = random.randrange(2, n - 1)
        v = pow(a, s, n)
        if v != 1:
            i = 0
            while v != (n - 1):
                if i == t - 1:
                    return False
                else:
                    i = i + 1
                    v = (v**2) % n
        k += 2
    return True


def _is_prime(n: int) -> bool:
    lowPrimes: list[int] = [
        3,
        5,
        7,
        11,
        13,
        17,
        19,
        23,
        29,
        31,
        37,
        41,
        43,
        47,
        53,
        59,
        61,
        67,
        71,
        73,
        79,
        83,
        89,
        97,
        101,
        103,
        107,
        109,
        113,
        127,
        131,
        137,
        139,
        149,
        151,
        157,
        163,
        167,
        173,
        179,
        181,
        191,
        193,
        197,
        199,
        211,
        223,
        227,
        229,
        233,
        239,
        241,
        251,
        257,
        263,
        269,
        271,
        277,
        281,
        283,
        293,
        307,
        311,
        313,
        317,
        331,
        337,
        347,
        349,
        353,
        359,
        367,
        373,
        379,
        383,
        389,
        397,
        401,
        409,
        419,
        421,
        431,
        433,
        439,
        443,
        449,
        457,
        461,
        463,
        467,
        479,
        487,
        491,
        499,
        503,
        509,
        521,
        523,
        541,
        547,
        557,
        563,
        569,
        571,
        577,
        587,
        593,
        599,
        601,
        607,
        613,
        617,
        619,
        631,
        641,
        643,
        647,
        653,
        659,
        661,
        673,
        677,
        683,
        691,
        701,
        709,
        719,
        727,
        733,
        739,
        743,
        751,
        757,
        761,
        769,
        773,
        787,
        797,
        809,
        811,
        821,
        823,
        827,
        829,
        839,
        853,
        857,
        859,
        863,
        877,
        881,
        883,
        887,
        907,
        911,
        919,
        929,
        937,
        941,
        947,
        953,
        967,
        971,
        977,
        983,
        991,
        997,
    ]
    if n >= 3:
        if n & 1 != 0:
            for p in lowPrimes:
                if n == p:
                    return True
                if n % p == 0:
                    return False
            return _rabin_miller(n)
    return False


def long_random_prime(k: int) -> int:
    """Generates a random prime.

    :param k: the desired bit length of the prime
    :returns: a random prime of bit length k

    """
    r = int(100 * (math.log(k, 2) + 1))
    r_ = r
    while r > 0:
        n = random.randrange(2 ** (k - 1), 2 ** (k))
        r -= 1
        if _is_prime(n):
            return n
    return r_


class RabinKarp:
    """The RabinKarp class finds the first occurence of a pattern string in a
    text string.

    This implementation verifies candidate matches after comparing hashes.

    """

    def __init__(self, pat: str) -> None:
        """Preprocesses the pattern string.

        :param pat: the pattern string

        """
        self.pat = pat
        self.M: int = len(pat)
        self.R: int = 256
        self.Q: int = long_random_prime(32)
        self.RM: int = 1
        for _ in range(1, self.M):
            self.RM = (self.R * self.RM) % self.Q
        self.patHash: int = self._hash(pat, self.M)

    def search(self, txt: str) -> int:
        """Returns the index of the first occurrrence of the pattern string in
        the text string.

        :param txt: the text string
        :return: the index of the first occurrence of the pattern string
            in the text string; N if no such match

        """
        N = len(txt)
        M = self.M
        if N < M:
            return N
        RM = self.RM
        Q = self.Q
        R = self.R
        patHash = self.patHash
        txtHash = self._hash(txt, M)
        if patHash == txtHash and self._check(txt, 0):
            return 0
        for i in range(M, N):
            txtHash = (txtHash + Q - RM * (ord(txt[i - M]) % Q)) % Q
            txtHash = ((txtHash * R) + ord(txt[i])) % Q
            offset = i - M + 1
            if patHash == txtHash and self._check(txt, offset):
                return offset
        return N

    def _check(self, txt: str, offset: int) -> bool:
        for j in range(self.M):
            if self.pat[j] != txt[offset + j]:
                return False
        return True

    def _hash(self, key: str, M: int) -> int:
        h = 0
        for j in range(0, min(len(key), M)):
            h = ((self.R * h) + ord(key[j])) % self.Q
        return h


def main() -> None:
    """Takes a pattern string and an input string as command-line arguments;
    searches for the pattern string in the text string; and prints the first
    occurrence of the pattern string in the text string.

    Will print the pattern after the end of the string if no match is
    found.

    """
    import sys

    pat = sys.argv[1]
    txt = sys.argv[2]
    rk = RabinKarp(pat)
    print(f"text:    {txt}")
    offset = rk.search(txt)
    print("pattern:", end=" ")
    for _ in range(0, offset):
        print("", end=" ")
    print(pat)


if __name__ == "__main__":
    main()
