
import os
from datetime import datetime
from io import StringIO
from contextlib import redirect_stdout

from diagnostics.network import run_network_diagnostics
from diagnostics.dns import check_dns_resolution
from diagnostics.system import get_system_information
from diagnostics.storage import check_storage


def capture_output(function):
    """Capture the printed output of a diagnostic function."""

    buffer = StringIO()

    with redirect_stdout(buffer):
        function()

    return buffer.getvalue()


def generate_report():

    print("\nGenerating diagnostic report...")

    # Capture all diagnostic results
    network = capture_output(run_network_diagnostics)
    dns = capture_output(check_dns_resolution)
    system = capture_output(get_system_information)
    storage = capture_output(check_storage)

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    readable_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    # Create report directory if it doesn't exist
    project_folder = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    report_folder = os.path.join(project_folder, "reports")
    os.makedirs(report_folder, exist_ok=True)

    filename = f"diagnostic_report_{timestamp}.txt"
    filepath = os.path.join(report_folder, filename)

    # Combine all results
    report_content = f"""
PC TROUBLESHOOTING TOOLKIT
========================================
Date: {readable_date}

{network}

{dns}

{system}

{storage}
========================================
END OF REPORT
"""

    # Save report
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report_content)

    print("Report generated successfully!")
    print("Saved at:", filepath)


if __name__ == "__main__":
    generate_report()
