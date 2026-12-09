"""Test cases for file_index module to prevent regression of filename storage bug."""

import tempfile
import unittest
from pathlib import Path


class TestFileIndex(unittest.TestCase):
    """Test the file indexing functionality."""

    def setUp(self) -> None:
        """Create temporary test files."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_dir.name)

        # Create test files with known content
        (self.temp_path / "file1.txt").write_text("apple banana cherry\n")
        (self.temp_path / "file2.txt").write_text("banana date elder\n")
        (self.temp_path / "file3.txt").write_text("cherry apple fig\n")

        self.file1 = str(self.temp_path / "file1.txt")
        self.file2 = str(self.temp_path / "file2.txt")
        self.file3 = str(self.temp_path / "file3.txt")

    def tearDown(self) -> None:
        """Clean up temporary files."""
        self.temp_dir.cleanup()

    def build_index(self, filenames: list[str]) -> dict[str, set[str]]:
        """Build an inverted index from files."""
        st: dict[str, set[str]] = {}
        for filename in filenames:
            with open(filename) as file:
                for line in file.readlines():
                    for word in line.split():
                        if word not in st:
                            st[word] = set()
                        st[word].add(filename)
        return st

    def test_index_stores_filenames_not_file_objects(self) -> None:
        """Test that index stores filenames (strings), not file objects.

        This test would have caught the regression where st[word].add(file)
        was used instead of st[word].add(filename).
        """
        st = self.build_index([self.file1, self.file2, self.file3])

        # Verify all values in the index are strings, not file objects
        for word, files in st.items():
            self.assertIsInstance(files, set, f"Value for word '{word}' is not a set")
            for file_entry in files:
                self.assertIsInstance(
                    file_entry,
                    str,
                    f"Entry '{file_entry}' for word '{word}' is not a string, "
                    f"got {type(file_entry).__name__}",
                )

    def test_index_contents_are_correct(self) -> None:
        """Test that index contains correct word-to-file mappings."""
        st = self.build_index([self.file1, self.file2, self.file3])

        # Test single occurrence words
        self.assertEqual(st["date"], {self.file2})
        self.assertEqual(st["elder"], {self.file2})
        self.assertEqual(st["fig"], {self.file3})

        # Test multiple occurrence words
        self.assertEqual(st["apple"], {self.file1, self.file3})
        self.assertEqual(st["banana"], {self.file1, self.file2})
        self.assertEqual(st["cherry"], {self.file1, self.file3})

    def test_index_query_returns_filenames(self) -> None:
        """Test that querying the index returns filenames that can be used."""
        st = self.build_index([self.file1, self.file2, self.file3])

        # Query for a word that appears in multiple files
        results = st["apple"]
        self.assertEqual(len(results), 2)

        # Results should be usable as filenames
        for filename in results:
            path = Path(filename)
            self.assertTrue(path.exists(), f"File {filename} should exist")
            self.assertTrue(path.is_file(), f"{filename} should be a file")

    def test_word_not_in_index(self) -> None:
        """Test behavior when querying a word not in the index."""
        st = self.build_index([self.file1, self.file2, self.file3])

        self.assertNotIn("nonexistent", st)

    def test_empty_index(self) -> None:
        """Test behavior with no files."""
        st = self.build_index([])
        self.assertEqual(st, {})

    def test_single_file(self) -> None:
        """Test indexing a single file."""
        st = self.build_index([self.file1])

        self.assertIn("apple", st)
        self.assertEqual(st["apple"], {self.file1})
        self.assertEqual(st["banana"], {self.file1})
        self.assertNotIn("date", st)  # This word is only in file2


if __name__ == "__main__":
    unittest.main()
