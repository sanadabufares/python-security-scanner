import unittest
from scanner import scan_directory
from delete import delete_suspicious_files
from logger import log_suspicious_files
from safe import mark_safe


class TestProjectFunctions(unittest.TestCase):

    def test_scan_directory(self):
        result = scan_directory("test_file.txt")
        self.assertIn(result, ["safe", "suspicious", "infected"])

    def test_delete_suspicious_files(self):
        self.assertTrue(delete_suspicious_files("test_file.txt"))

    def test_log_suspicious_files(self):
        self.assertTrue(log_suspicious_files("Test event"))

    def test_is_safe(self):

        self.assertTrue(mark_safe("clean_file.txt"))
        self.assertFalse(mark_safe("virus.exe"))

if __name__ == "__main__":
    unittest.main()
