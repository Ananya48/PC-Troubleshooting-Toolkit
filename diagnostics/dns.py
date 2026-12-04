
import subprocess


def check_dns_resolution(domain="google.com"):

    print("\n--- DNS DIAGNOSTICS ---")

    try:
        result = subprocess.run(
            ["nslookup", domain],
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout + result.stderr

        if (
            result.returncode == 0
            and "Name:" in output
            and domain.lower() in output.lower()
            and "Non-existent domain" not in output
        ):
            print("DNS Status: SUCCESS")
            print(output)

        else:
            print("DNS Status: FAILED")
            print(output)

    except subprocess.TimeoutExpired:
        print("DNS lookup timed out.")

    except Exception as error:
        print(f"DNS diagnostic error: {error}")
