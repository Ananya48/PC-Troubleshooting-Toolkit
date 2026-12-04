import unittest
import subprocess
from unittest.mock import patch, MagicMock
from diagnostics.dns import check_dns_resolution


class TestDNSDiagnostics(unittest.TestCase):

    @patch("diagnostics.dns.subprocess.run")
    def test_successful_dns_resolution(self, mock_run):

        # Simulate successful DNS lookup
        dns_result = MagicMock()
        dns_result.returncode = 0
        dns_result.stdout = (
            "Name: google.com\n"
            "Addresses: 142.250.66.14"
        )
        dns_result.stderr = ""

        mock_run.return_value = dns_result

        with patch("builtins.print") as mock_print:
            check_dns_resolution("google.com")

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("DNS Status: SUCCESS", output)
        self.assertIn("google.com", output)
    
    @patch("diagnostics.dns.subprocess.run")
    def test_invalid_domain(self, mock_run):

        # Simulate an unsuccessful DNS lookup
        dns_result = MagicMock()
        dns_result.returncode = 1
        dns_result.stdout = (
            "Server: UnKnown\n"
            "Address: 10.0.0.1\n"
            "*** UnKnown can't find invalid-domain.com: Non-existent domain"
        )
        dns_result.stderr = ""

        mock_run.return_value = dns_result

        with patch("builtins.print") as mock_print:
            check_dns_resolution("invalid-domain.com")

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("DNS Status: FAILED", output)

    @patch("diagnostics.dns.subprocess.run")
    def test_dns_timeout(self, mock_run):

        # Simulate DNS command timeout
        mock_run.side_effect = subprocess.TimeoutExpired(
            cmd="nslookup",
            timeout=10
        )

        with patch("builtins.print") as mock_print:
            check_dns_resolution("google.com")

        output = " ".join(
            " ".join(str(arg) for arg in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("DNS lookup timed out.", output)
if __name__ == "__main__":
    unittest.main()