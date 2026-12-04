
import unittest
import os
import tempfile
from unittest.mock import patch

from diagnostics.report import generate_report


class TestReportGeneration(unittest.TestCase):

    def test_report_file_created(self):

        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:

            # Simulate the project directory
            fake_file_path = os.path.join(
                temp_dir, "diagnostics", "report.py"
            )

            # Mock diagnostic functions to avoid running real diagnostics
            with patch(
                "diagnostics.report.os.path.abspath",
                return_value=fake_file_path
            ), patch("diagnostics.report.run_network_diagnostics"), \
              patch("diagnostics.report.check_dns_resolution"), \
              patch("diagnostics.report.get_system_information"), \
              patch("diagnostics.report.check_storage"):

                with patch("builtins.print"):
                    generate_report()

            # Check the reports folder
            report_folder = os.path.join(temp_dir, "reports")

            # Get the generated files
            generated_files = os.listdir(report_folder)

            # Verify that a report file was created
            self.assertEqual(len(generated_files), 1)
            self.assertTrue(
                generated_files[0].startswith("diagnostic_report_")
            )
            self.assertTrue(
                generated_files[0].endswith(".txt")
            )

    def test_report_contains_diagnostic_results(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            fake_file_path = os.path.join(
                temp_dir, "diagnostics", "report.py"
            )

            with patch(
                "diagnostics.report.os.path.abspath",
                return_value=fake_file_path
            ), patch(
                "diagnostics.report.run_network_diagnostics"
            ), patch(
                "diagnostics.report.check_dns_resolution"
            ), patch(
                "diagnostics.report.get_system_information"
            ), patch(
                "diagnostics.report.check_storage"
            ):

                with patch("diagnostics.report.capture_output") as mock_capture:

                    mock_capture.side_effect = [
                        "Network Test Result",
                        "DNS Test Result",
                        "System Test Result",
                        "Storage Test Result"
                    ]

                    with patch("builtins.print"):
                        generate_report()

            report_folder = os.path.join(temp_dir, "reports")

            report_file = os.path.join(
                report_folder, os.listdir(report_folder)[0]
            )

            with open(report_file, "r", encoding="utf-8") as file:
                content = file.read()

            self.assertIn("Network Test Result", content)
            self.assertIn("DNS Test Result", content)
            self.assertIn("System Test Result", content)
            self.assertIn("Storage Test Result", content)
