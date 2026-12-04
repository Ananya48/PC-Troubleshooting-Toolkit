
import subprocess


def run_command(command):
    """Execute a Windows diagnostic command."""

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15
        )

        return result

    except subprocess.TimeoutExpired:
        return None

    except Exception as error:
        print(f"Command execution error: {error}")
        return None


def check_ip_configuration():
    print("\n--- IP CONFIGURATION ---")
    print(run_command(["ipconfig", "/all"]))


def check_internet_connection():
    print("\n--- INTERNET CONNECTIVITY ---")
    print(run_command(["ping", "-n", "4", "8.8.8.8"]))


def check_dns():
    print("\n--- DNS RESOLUTION ---")
    print(run_command(["nslookup", "google.com"]))



def run_network_diagnostics():

    print("\n========== DIAGNOSTIC REPORT ==========")

    # Check internet connectivity
    ping_result = run_command(
        ["ping", "-n", "4", "8.8.8.8"]
    )

    if ping_result is None:
        internet_status = False
    else:
        internet_status = ping_result.returncode == 0

    # Check DNS resolution
    dns_result = run_command(
        ["nslookup", "google.com"]
    )

    if dns_result is None:
        dns_status = False
    else:
        dns_output = dns_result.stdout

        dns_status = (
            dns_result.returncode == 0
            and "Name:" in dns_output
            and "google.com" in dns_output
        )

    print("IP Configuration: CHECKED")

    print(
        "Internet Connectivity:",
        "PASS" if internet_status else "FAILED"
    )

    print(
        "DNS Resolution:",
        "PASS" if dns_status else "FAILED"
    )

    if internet_status and dns_status:
        print("\nOverall Status: CONNECTED")

    elif internet_status:
        print("\nOverall Status: DNS ISSUE SUSPECTED")

    else:
        print("\nOverall Status: CONNECTIVITY ISSUE SUSPECTED")

