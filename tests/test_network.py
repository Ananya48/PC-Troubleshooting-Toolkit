import unittest
from unittest.mock import patch, MagicMock

from diagnostics.network import run_network_diagnostics


class TestNetworkDiagnostics(unittest.TestCase):

    @patch("diagnostics.network.run_command")
    def test_successful_network_connection(self, mock_run):

        # Simulate successful ping
        ping_result = MagicMock()
        ping_result.returncode = 0

        # Simulate successful DNS lookup
        dns_result = MagicMock()
        dns_result.returncode = 0
        dns_result.stdout = "Name: google.com\nAddresses: 142.250.66.14"

        mock_run.side_effect = [ping_result, dns_result]

        with patch("builtins.print") as mock_print:
            run_network_diagnostics()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Internet Connectivity: PASS", output)
        self.assertIn("DNS Resolution: PASS", output)
        self.assertIn("Overall Status: CONNECTED", output)
    
    @patch("diagnostics.network.run_command")
    def test_failed_network_connection(self, mock_run):

        # Simulate failed ping
        ping_result = MagicMock()
        ping_result.returncode = 1

        # Simulate successful DNS lookup
        dns_result = MagicMock()
        dns_result.returncode = 0
        dns_result.stdout = "Name: google.com\nAddresses: 142.250.66.14"

        mock_run.side_effect = [ping_result, dns_result]

        with patch("builtins.print") as mock_print:
            run_network_diagnostics()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Internet Connectivity: FAILED", output)
        self.assertIn("Overall Status: CONNECTIVITY ISSUE SUSPECTED", output)
    
    @patch("diagnostics.network.run_command")
    def test_dns_failure(self, mock_run):

        # Simulate successful ping
        ping_result = MagicMock()
        ping_result.returncode = 0

        # Simulate failed DNS lookup
        dns_result = MagicMock()
        dns_result.returncode = 1
        dns_result.stdout = ""

        mock_run.side_effect = [ping_result, dns_result]

        with patch("builtins.print") as mock_print:
            run_network_diagnostics()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Internet Connectivity: PASS", output)
        self.assertIn("DNS Resolution: FAILED", output)
        self.assertIn("Overall Status: DNS ISSUE SUSPECTED", output)

    @patch("diagnostics.network.run_command")
    def test_network_command_timeout(self, mock_run):

        # Simulate a timeout during ping
        mock_run.side_effect = [None, None]

        with patch("builtins.print") as mock_print:
            run_network_diagnostics()

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("Internet Connectivity: FAILED", output)
        self.assertIn("DNS Resolution: FAILED", output)
        self.assertIn("CONNECTIVITY ISSUE SUSPECTED", output)
if __name__ == "__main__":
    unittest.main()