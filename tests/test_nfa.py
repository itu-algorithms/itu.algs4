import unittest

from itu.algs4.strings.nfa import NFA


class TestNFA(unittest.TestCase):
    """Tests for NFA-based regex matching."""

    def test_alternation(self) -> None:
        """Alternation (|) works correctly."""
        nfa = NFA("(A*B|AC)D")
        self.assertTrue(nfa.recognizes("AAAABD"))
        self.assertTrue(nfa.recognizes("BD"))
        self.assertTrue(nfa.recognizes("ACD"))
        self.assertFalse(nfa.recognizes("AAAD"))

    def test_simple_concatenation(self) -> None:
        """Simple concatenation of chars."""
        nfa = NFA("AA")
        self.assertTrue(nfa.recognizes("AA"))
        self.assertFalse(nfa.recognizes("AB"))
        self.assertFalse(nfa.recognizes("A"))

    def test_kleene_star(self) -> None:
        """Kleene star (*) works correctly."""
        nfa = NFA("A*")
        self.assertTrue(nfa.recognizes(""))
        self.assertTrue(nfa.recognizes("A"))
        self.assertTrue(nfa.recognizes("AAA"))
        self.assertFalse(nfa.recognizes("B"))

    def test_kleene_with_alternation(self) -> None:
        """Kleene star with alternation."""
        nfa = NFA("(a|b)*abb")
        self.assertTrue(nfa.recognizes("abb"))
        self.assertTrue(nfa.recognizes("aabb"))
        self.assertTrue(nfa.recognizes("babb"))
        self.assertTrue(nfa.recognizes("ababb"))
        self.assertFalse(nfa.recognizes("ab"))
        self.assertFalse(nfa.recognizes("abc"))

    def test_single_char_pattern(self) -> None:
        """Single character pattern."""
        nfa = NFA("A")
        self.assertTrue(nfa.recognizes("A"))
        self.assertFalse(nfa.recognizes("B"))
        self.assertFalse(nfa.recognizes("AA"))

    def test_empty_pattern(self) -> None:
        """Empty pattern recognizes empty string only."""
        nfa = NFA("")
        self.assertTrue(nfa.recognizes(""))
        self.assertFalse(nfa.recognizes("A"))

    def test_complex_pattern(self) -> None:
        """More complex pattern with multiple operators."""
        nfa = NFA("(AB|BA)*")
        self.assertTrue(nfa.recognizes(""))
        self.assertTrue(nfa.recognizes("AB"))
        self.assertTrue(nfa.recognizes("BA"))
        self.assertTrue(nfa.recognizes("ABBA"))
        self.assertTrue(nfa.recognizes("BAAB"))
        self.assertFalse(nfa.recognizes("ABC"))
        self.assertFalse(nfa.recognizes("AAB"))


if __name__ == "__main__":
    unittest.main()
