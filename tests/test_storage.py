import unittest
from unittest.mock import patch

from diagnostics.storage import check_storage


class TestStorageDiagnostics(unittest.TestCase):

    @patch("diagnostics.storage.shutil.disk_usage")
    def test_healthy_storage(self, mock_disk_usage):

        # Simulate a drive with 80% free space
        mock_disk_usage.return_value = (
            100 * 1024**3,
            20 * 1024**3,
            80 * 1024**3
        )

        with patch("builtins.print") as mock_print:
            check_storage()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("HEALTHY", output)

    @patch("diagnostics.storage.shutil.disk_usage")
    def test_critical_storage(self, mock_disk_usage):

        # Simulate a drive with only 5 GB free
        mock_disk_usage.return_value = (
            100 * 1024**3,
            95 * 1024**3,
            5 * 1024**3
        )

        with patch("builtins.print") as mock_print:
            check_storage()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("CRITICAL", output)
        
    @patch("diagnostics.storage.shutil.disk_usage")
    def test_warning_storage(self, mock_disk_usage):

        # Simulate 95% storage usage
        mock_disk_usage.return_value = (
            400 * 1024**3,
            380 * 1024**3,
            20 * 1024**3
        )

        with patch("builtins.print") as mock_print:
            check_storage()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("WARNING", output)
    
    @patch("diagnostics.storage.shutil.disk_usage")
    def test_unavailable_drive(self, mock_disk_usage):

        # Simulate an unavailable drive
        mock_disk_usage.side_effect = OSError("Drive not found")

        with patch("builtins.print") as mock_print:
            check_storage()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("UNAVAILABLE", output)
        self.assertIn("Drive not found", output)

if __name__ == "__main__":
    unittest.main()