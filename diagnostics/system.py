
import platform
import subprocess


def get_system_information():

    print("\n========== SYSTEM INFORMATION ==========")

    # Computer name
    computer_name = platform.node()

    # Operating system
    operating_system = platform.system()

    # Windows version
    windows_version = platform.version()

    # Processor
    processor = platform.processor()

    # System architecture
    architecture = platform.architecture()[0]

    # RAM information using Windows PowerShell
    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
            ],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode == 0 and result.stdout.strip().isdigit():
            ram_bytes = int(result.stdout.strip())
            ram_gb = round(ram_bytes / (1024 ** 3), 2)
        else:
            ram_gb = "Unavailable"

    except subprocess.TimeoutExpired:
        ram_gb = "Unavailable (PowerShell timed out)"

    except Exception as error:
        ram_gb = f"Unavailable ({error})"

    print("Computer Name:", computer_name)
    print("Operating System:", operating_system)
    print("Windows Version:", windows_version)
    print("Processor:", processor)
    print("Architecture:", architecture)
    print("Installed RAM:", ram_gb, "GB")


if __name__ == "__main__":
    get_system_information()
