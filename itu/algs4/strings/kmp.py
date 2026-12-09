# Created for BADS 2018
# See README.md for details
# This is python3

"""
The KMP (Knuth-Morris-Pratt) class finds the first occurrence
of a pattern string in a text string.
This implementation uses a version of the Knuth-Morris-Pratt substring search
algorithm. The version takes time as space proportional to
N + M R in the worst case, where N is the length
of the text string, M is the length of the pattern, and R
is the alphabet size.
"""


class KMP:
    def __init__(self, pat: str, radix: int = 256) -> None:
        """Preprocesses the pattern string.

        :param pat: the pattern string
        :param radix: alphabet size, one greater than the largest supported code point
        :raises ValueError: if radix is nonpositive or a pattern character is outside it

        """
        if radix <= 0:
            raise ValueError("radix must be positive")
        if any(ord(char) >= radix for char in pat):
            raise ValueError("pattern contains a character outside the radix")
        self.pat = pat
        M = len(pat)
        self.dfa = [[0] * M for _ in range(radix)]
        if M == 0:
            return
        self.dfa[ord(pat[0])][0] = 1
        X = 0
        for j in range(1, M):
            # Compute dfa[][j]
            for c in range(radix):
                self.dfa[c][j] = self.dfa[c][X]  # Copy mismatch cases
            self.dfa[ord(pat[j])][j] = j + 1  # Set match case
            X = self.dfa[ord(pat[j])][X]  # Update restart state

    def search(self, txt: str) -> int:
        """Returns the index of the first occurrrence of the pattern string in the
        text string.

        :param txt: the text string
        :return: the index of the first occurrence of the pattern string
            in the text string, 0 for an empty pattern, or N if no match exists
        :raises ValueError: if the search encounters a character outside the radix

        """
        N = len(txt)
        M = len(self.pat)
        j = 0
        i = 0
        while i < N and j < M:
            code_point = ord(txt[i])
            if code_point >= len(self.dfa):
                raise ValueError("text contains a character outside the radix")
            j = self.dfa[code_point][j]
            i += 1
        if j == M:  # found (hit end of pattern)
            return i - M
        else:  # not found (hit end of text)
            return N


def main() -> None:
    """Takes a pattern string and an input string as command-line arguments;
    searches for the pattern string in the text string; and prints the first
    occurrence of the pattern string in the text string.

    Will print the pattern after the end of the string if no match is
    found.

    """
    pat = sys.argv[1]
    txt = sys.argv[2]
    kmp = KMP(pat)
    print(f"text:    {txt}")
    offset = kmp.search(txt)
    print("pattern: ", end="")
    for _ in range(0, offset):
        print("", end=" ")
    print(pat)


if __name__ == "__main__":
    import sys

    main()
