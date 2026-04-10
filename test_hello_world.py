import os
import unittest


class TestHelloWorldFile(unittest.TestCase):
    """Tests for hello_world.txt"""

    FILE_PATH = os.path.join(os.path.dirname(__file__), "hello_world.txt")

    def test_file_exists(self):
        """Test that hello_world.txt exists."""
        self.assertTrue(os.path.exists(self.FILE_PATH), "hello_world.txt should exist")

    def test_file_is_not_empty(self):
        """Test that hello_world.txt is not empty."""
        self.assertGreater(os.path.getsize(self.FILE_PATH), 0, "hello_world.txt should not be empty")

    def test_file_content(self):
        """Test that hello_world.txt contains 'Hello, World!'"""
        with open(self.FILE_PATH, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Hello, World!", content, "File should contain 'Hello, World!'")

    def test_file_content_exact(self):
        """Test that hello_world.txt content is exactly 'Hello, World!' (stripped)."""
        with open(self.FILE_PATH, "r", encoding="utf-8") as f:
            content = f.read().strip()
        self.assertEqual(content, "Hello, World!", "File content should be exactly 'Hello, World!'")

    def test_file_extension(self):
        """Test that the file has a .txt extension."""
        self.assertTrue(self.FILE_PATH.endswith(".txt"), "File should have a .txt extension")


if __name__ == "__main__":
    unittest.main()
