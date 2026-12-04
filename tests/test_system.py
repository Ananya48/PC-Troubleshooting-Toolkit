
import unittest
import subprocess
from unittest.mock import patch, MagicMock

from diagnostics.system import get_system_information


class TestSystemDiagnostics(unittest.TestCase):

    # Test 1: System information retrieval
    @patch("diagnostics.system.platform.node")
    @patch("diagnostics.system.platform.system")
    @patch("diagnostics.system.platform.version")
    @patch("diagnostics.system.platform.processor")
    @patch("diagnostics.system.platform.architecture")
    def test_system_information(
        self,
        mock_architecture,
        mock_processor,
        mock_version,
        mock_system,
        mock_node
    ):

        mock_node.return_value = "TEST-PC"
        mock_system.return_value = "Windows"
        mock_version.return_value = "10.0"
        mock_processor.return_value = "Intel"
        mock_architecture.return_value = ("64bit", "WindowsPE")

        with patch("builtins.print") as mock_print:
            get_system_information()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("TEST-PC", output)
        self.assertIn("Windows", output)
        self.assertIn("Intel", output)
        self.assertIn("64bit", output)

    # Test 2: Successful RAM detection
    @patch("diagnostics.system.subprocess.run")
    def test_ram_detection(self, mock_run):

        # Simulate 8 GB RAM in bytes
        ram_bytes = 8 * (1024 ** 3)

        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = str(ram_bytes)

        mock_run.return_value = mock_result

        with patch("builtins.print") as mock_print:
            get_system_information()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Installed RAM: 8.0 GB", output)

    # Test 3: RAM information unavailable
    @patch("diagnostics.system.subprocess.run")
    def test_ram_unavailable(self, mock_run):

        # Simulate PowerShell command failure
        mock_result = MagicMock()
        mock_result.returncode = 1
        mock_result.stdout = ""

        mock_run.return_value = mock_result

        with patch("builtins.print") as mock_print:
            get_system_information()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Installed RAM: Unavailable GB", output)

    # Test 4: PowerShell command timeout
    @patch("diagnostics.system.subprocess.run")
    def test_ram_timeout(self, mock_run):

        # Simulate PowerShell timeout
        mock_run.side_effect = subprocess.TimeoutExpired(
            cmd="powershell",
            timeout=15
        )

        with patch("builtins.print") as mock_print:
            get_system_information()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn(
            "Unavailable (PowerShell timed out)",
            output
        )
