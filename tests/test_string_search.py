import unittest

from itu.algs4.strings.boyer_moore import BoyerMoore
from itu.algs4.strings.kmp import KMP
from itu.algs4.strings.rabin_karp import RabinKarp
from itu.algs4.strings.trie_st import TrieST
from itu.algs4.strings.tst import TST


class TestKMP(unittest.TestCase):
    """Tests for Knuth-Morris-Pratt substring search."""

    def test_kmp_found_at_start(self) -> None:
        """Pattern found at the start of text."""
        kmp = KMP("ab")
        self.assertEqual(kmp.search("abcd"), 0)

    def test_kmp_found_at_middle(self) -> None:
        """Pattern found in the middle of text."""
        kmp = KMP("bc")
        self.assertEqual(kmp.search("abcd"), 1)

    def test_kmp_found_at_end(self) -> None:
        """Pattern found at the end of text."""
        kmp = KMP("cd")
        self.assertEqual(kmp.search("abcd"), 2)

    def test_kmp_not_found(self) -> None:
        """Pattern not found in text; returns len(txt)."""
        kmp = KMP("xy")
        txt = "abcd"
        self.assertEqual(kmp.search(txt), len(txt))

    def test_kmp_pattern_equals_text(self) -> None:
        """Pattern equals entire text."""
        kmp = KMP("abcd")
        self.assertEqual(kmp.search("abcd"), 0)

    def test_kmp_pattern_longer_than_text(self) -> None:
        """Pattern longer than text; returns len(txt)."""
        kmp = KMP("abcdef")
        txt = "abc"
        self.assertEqual(kmp.search(txt), len(txt))

    def test_kmp_single_char_pattern(self) -> None:
        """Single character pattern."""
        kmp = KMP("b")
        self.assertEqual(kmp.search("abcd"), 1)

    def test_kmp_overlapping_matches(self) -> None:
        """Pattern with overlapping potential matches (e.g., 'aa' in 'aaa')."""
        kmp = KMP("aa")
        self.assertEqual(kmp.search("aaa"), 0)


class TestBoyerMoore(unittest.TestCase):
    """Tests for Boyer-Moore substring search."""

    def test_boyer_moore_found_at_start(self) -> None:
        """Pattern found at the start of text."""
        bm = BoyerMoore("ab")
        self.assertEqual(bm.search("abcd"), 0)

    def test_boyer_moore_found_at_middle(self) -> None:
        """Pattern found in the middle of text."""
        bm = BoyerMoore("bc")
        self.assertEqual(bm.search("abcd"), 1)

    def test_boyer_moore_found_at_end(self) -> None:
        """Pattern found at the end of text."""
        bm = BoyerMoore("cd")
        self.assertEqual(bm.search("abcd"), 2)

    def test_boyer_moore_not_found(self) -> None:
        """Pattern not found in text; returns len(txt)."""
        bm = BoyerMoore("xy")
        txt = "abcd"
        self.assertEqual(bm.search(txt), len(txt))

    def test_boyer_moore_pattern_equals_text(self) -> None:
        """Pattern equals entire text."""
        bm = BoyerMoore("abcd")
        self.assertEqual(bm.search("abcd"), 0)

    def test_boyer_moore_pattern_longer_than_text(self) -> None:
        """Pattern longer than text; returns len(txt)."""
        bm = BoyerMoore("abcdef")
        txt = "abc"
        self.assertEqual(bm.search(txt), len(txt))

    def test_boyer_moore_single_char_pattern(self) -> None:
        """Single character pattern."""
        bm = BoyerMoore("b")
        self.assertEqual(bm.search("abcd"), 1)

    def test_boyer_moore_bad_char_rule(self) -> None:
        """Pattern requiring bad-character rule skips."""
        bm = BoyerMoore("needle")
        self.assertEqual(bm.search("a needle in a haystack"), 2)


class TestRabinKarp(unittest.TestCase):
    """Tests for Rabin-Karp substring search."""

    def test_rabin_karp_found_at_start(self) -> None:
        """Pattern found at the start of text."""
        rk = RabinKarp("ab")
        self.assertEqual(rk.search("abcd"), 0)

    def test_rabin_karp_found_at_middle(self) -> None:
        """Pattern found in the middle of text."""
        rk = RabinKarp("bc")
        self.assertEqual(rk.search("abcd"), 1)

    def test_rabin_karp_found_at_end(self) -> None:
        """Pattern found at the end of text."""
        rk = RabinKarp("cd")
        self.assertEqual(rk.search("abcd"), 2)

    def test_rabin_karp_not_found(self) -> None:
        """Pattern not found in text; returns len(txt)."""
        rk = RabinKarp("xy")
        txt = "abcd"
        self.assertEqual(rk.search(txt), len(txt))

    def test_rabin_karp_pattern_equals_text(self) -> None:
        """Pattern equals entire text."""
        rk = RabinKarp("abcd")
        self.assertEqual(rk.search("abcd"), 0)

    def test_rabin_karp_pattern_longer_than_text(self) -> None:
        """Pattern longer than text; returns len(txt)."""
        rk = RabinKarp("abcdef")
        txt = "abc"
        self.assertEqual(rk.search(txt), len(txt))

    def test_rabin_karp_single_char_pattern(self) -> None:
        """Single character pattern."""
        rk = RabinKarp("b")
        self.assertEqual(rk.search("abcd"), 1)

    def test_rabin_karp_multi_char_pattern(self) -> None:
        """Multi-character pattern (triggers hash bug if present)."""
        rk = RabinKarp("hello")
        self.assertEqual(rk.search("hello world"), 0)

    def test_rabin_karp_multi_char_pattern_middle(self) -> None:
        """Multi-character pattern found in middle."""
        rk = RabinKarp("world")
        self.assertEqual(rk.search("hello world"), 6)


class TestTrieST(unittest.TestCase):
    """Tests for 256-way trie symbol table."""

    def test_trie_put_get(self) -> None:
        """Put and get operations."""
        st: TrieST[int] = TrieST()
        st.put("hello", 10)
        self.assertEqual(st.get("hello"), 10)

    def test_trie_get_not_found(self) -> None:
        """Get on non-existent key returns None."""
        st: TrieST[int] = TrieST()
        self.assertIsNone(st.get("missing"))

    def test_trie_contains(self) -> None:
        """Contains operation."""
        st: TrieST[int] = TrieST()
        st.put("test", 5)
        self.assertTrue(st.contains("test"))
        self.assertFalse(st.contains("other"))

    def test_trie_delete(self) -> None:
        """Delete operation."""
        st: TrieST[int] = TrieST()
        st.put("key", 1)
        self.assertTrue(st.contains("key"))
        st.delete("key")
        self.assertFalse(st.contains("key"))

    def test_trie_size(self) -> None:
        """Size tracking."""
        st: TrieST[int] = TrieST()
        self.assertEqual(st.size(), 0)
        st.put("a", 1)
        self.assertEqual(st.size(), 1)
        st.put("b", 2)
        self.assertEqual(st.size(), 2)
        st.delete("a")
        self.assertEqual(st.size(), 1)

    def test_trie_keys(self) -> None:
        """Iterate all keys."""
        st: TrieST[int] = TrieST()
        st.put("apple", 1)
        st.put("app", 2)
        st.put("application", 3)
        keys = [k for k in st.keys()]
        self.assertEqual(sorted(keys), ["app", "apple", "application"])

    def test_trie_keys_with_prefix(self) -> None:
        """Find keys with given prefix."""
        st: TrieST[int] = TrieST()
        st.put("apple", 1)
        st.put("app", 2)
        st.put("application", 3)
        st.put("banana", 4)
        keys = [k for k in st.keys_with_prefix("app")]
        self.assertEqual(sorted(keys), ["app", "apple", "application"])

    def test_trie_longest_prefix_of(self) -> None:
        """Find longest prefix."""
        st: TrieST[int] = TrieST()
        st.put("she", 1)
        st.put("shell", 2)
        st.put("shells", 3)
        self.assertEqual(st.longest_prefix_of("shellsort"), "shells")
        self.assertIsNone(st.longest_prefix_of("xyz"))

    def test_trie_keys_that_match(self) -> None:
        """Find keys matching pattern with wildcard."""
        st: TrieST[int] = TrieST()
        st.put("hello", 1)
        st.put("jello", 2)
        st.put("test", 3)
        keys = [k for k in st.keys_that_match("...lo")]
        self.assertEqual(sorted(keys), ["hello", "jello"])


class TestTST(unittest.TestCase):
    """Tests for ternary search trie symbol table."""

    def test_tst_put_get(self) -> None:
        """Put and get operations."""
        st: TST[int] = TST()
        st.put("hello", 10)
        self.assertEqual(st.get("hello"), 10)

    def test_tst_get_not_found(self) -> None:
        """Get on non-existent key returns None."""
        st: TST[int] = TST()
        self.assertIsNone(st.get("missing"))

    def test_tst_contains(self) -> None:
        """Contains operation."""
        st: TST[int] = TST()
        st.put("test", 5)
        self.assertTrue(st.contains("test"))
        self.assertFalse(st.contains("other"))

    def test_tst_size(self) -> None:
        """Size tracking."""
        st: TST[int] = TST()
        self.assertEqual(st.size(), 0)
        st.put("a", 1)
        self.assertEqual(st.size(), 1)
        st.put("b", 2)
        self.assertEqual(st.size(), 2)

    def test_tst_keys(self) -> None:
        """Iterate all keys."""
        st: TST[int] = TST()
        st.put("apple", 1)
        st.put("app", 2)
        st.put("application", 3)
        keys = [k for k in st.keys()]
        self.assertEqual(sorted(keys), ["app", "apple", "application"])

    def test_tst_keys_with_prefix(self) -> None:
        """Find keys with given prefix."""
        st: TST[int] = TST()
        st.put("apple", 1)
        st.put("app", 2)
        st.put("application", 3)
        st.put("banana", 4)
        keys = [k for k in st.keys_with_prefix("app")]
        self.assertEqual(sorted(keys), ["app", "apple", "application"])

    def test_tst_longest_prefix_of(self) -> None:
        """Find longest prefix."""
        st: TST[int] = TST()
        st.put("she", 1)
        st.put("shell", 2)
        st.put("shells", 3)
        self.assertEqual(st.longest_prefix_of("shellsort"), "shells")
        self.assertIsNone(st.longest_prefix_of("xyz"))

    def test_tst_keys_that_match(self) -> None:
        """Find keys matching pattern with wildcard."""
        st: TST[int] = TST()
        st.put("hello", 1)
        st.put("jello", 2)
        st.put("test", 3)
        keys = [k for k in st.keys_that_match("...lo")]
        self.assertEqual(sorted(keys), ["hello", "jello"])


if __name__ == "__main__":
    unittest.main()
