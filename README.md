# PC Troubleshooting Toolkit

A Python-based command-line application designed to perform basic PC diagnostics and investigate common network, DNS, system information, and storage-related issues.

The toolkit provides a menu-driven interface that allows users to run individual diagnostic checks, perform complete system diagnostics, and generate timestamped diagnostic reports.

## Features

- **Network Diagnostics:** Checks internet connectivity using ping and DNS lookup commands.
- **DNS Diagnostics:** Checks whether a domain name can be resolved successfully.
- **System Information:** Retrieves computer name, operating system, Windows version, processor, system architecture, and installed RAM.
- **Storage Diagnostics:** Displays total, used, and available disk space and identifies potential storage issues.
- **Complete Diagnostics:** Executes all diagnostic modules in a single operation.
- **Diagnostic Report Generation:** Captures diagnostic outputs and saves them in a timestamped text report.
- **Error Handling:** Handles command failures, timeouts, and unavailable system information.
- **Automated Testing:** Includes unit tests using Python's `unittest` framework and mock objects.

## Technology Stack

- **Programming Language:** Python 3.9
- **Operating System:** Windows
- **Standard Libraries:**
  - `subprocess` – Executes system diagnostic commands such as `ping` and `nslookup`.
  - `platform` – Retrieves operating system and processor information.
  - `shutil` – Checks disk storage usage.
  - `os` – Handles file paths and diagnostic report creation.
  - `datetime` – Generates timestamps for diagnostic reports.
  - `io` – Provides in-memory text streams for capturing diagnostic output.
  - `contextlib` – Redirects standard output during report generation.
  - `unittest` – Performs automated unit testing.
  - `unittest.mock` – Simulates diagnostic responses during testing.

## Real-World Troubleshooting Scenarios

The toolkit can assist with investigating common computer and network issues encountered in IT support environments.

### Scenario 1: Internet Connectivity Issues

**Problem:** A user reports that their computer cannot connect to the internet.

**Diagnostic Approach:**

- Execute a ping command to check connectivity with an external IP address.
- Check DNS lookup results.
- Review diagnostic output to identify possible connectivity or DNS issues.

**Expected Finding:** The toolkit reports whether the connectivity and DNS checks succeeded or failed.

### Scenario 2: Website or Domain Resolution Failure

**Problem:** A user is unable to access a particular website and suspects a DNS-related issue.

**Diagnostic Approach:**

- Run DNS diagnostics using `nslookup`.
- Check whether the requested domain resolves successfully.
- Review the DNS response for possible resolution failures.

**Expected Finding:** The toolkit reports whether DNS resolution was successful.

### Scenario 3: Low Disk Space

**Problem:** A user reports insufficient storage space on their computer.

**Diagnostic Approach:**

- Retrieve total disk capacity.
- Calculate used and available storage.
- Compare storage usage against configured thresholds.

**Expected Finding:** The toolkit classifies storage status as HEALTHY, WARNING, or CRITICAL based on its configured thresholds.

### Scenario 4: System Information Collection

**Problem:** An IT support technician needs basic information about a computer before troubleshooting.

**Diagnostic Approach:**

- Retrieve the computer name.
- Identify the operating system and Windows version.
- Retrieve processor and system architecture information.
- Check installed RAM.

**Expected Finding:** The toolkit displays the available system information.

### Scenario 5: Diagnostic Report Generation

**Problem:** A support technician needs a record of diagnostic results for documentation.

**Diagnostic Approach:**

- Execute the diagnostic functions.
- Capture their outputs.
- Combine the results into a timestamped text report.

**Expected Finding:** A diagnostic report containing the collected results is generated and saved in the project's `reports` directory.

## How It Works

The application follows a menu-driven workflow.

1. The user launches the application using `main.py`.
2. A command-line menu displays the available diagnostic options.
3. The user selects an individual diagnostic, complete diagnostics, or report generation.
4. The corresponding Python module executes the diagnostic checks.
5. Diagnostic results are displayed in the terminal.
6. If report generation is selected, the toolkit executes the diagnostic functions, captures their outputs, and saves them in a timestamped text file.

### Application Workflow

```text
              Start Application
                     |
                     v
                Display Menu
                     |
                     v
              Select an Option
                     |
        +------------+------------+
        |            |            |
        v            v            v
   Individual    Complete      Generate
   Diagnostics  Diagnostics    Report
        |            |            |
        v            v            v
   Run Selected  Run All       Run All
   Diagnostic    Checks        Checks
        |            |            |
        v            v            v
   Display       Display       Capture Results
   Results       Results           |
                                   v
                             Save Text Report
                                   |
                                   v
                                  Exit
```

**Note:** Individual diagnostics include network, DNS, system information, and storage checks. Complete diagnostics execute all four checks together. Report generation is a separate menu option that collects the diagnostic outputs.

## Installation & Usage

### Prerequisites

- Python 3.9 or later
- Windows operating system
- Command Prompt or PowerShell

### 1. Clone the Repository

```bash
git clone https://github.com/Ananya48/PC-Troubleshooting-Toolkit.git
```

### 2. Navigate to the Project Directory

```bash
cd PC-Troubleshooting-Toolkit
```

### 3. Run the Application

```bash
python main.py
```

### 4. Select a Diagnostic Option

The application displays the following menu:

```text
=============================================
       PC TROUBLESHOOTING TOOLKIT
=============================================

1. Network Diagnostics
2. DNS Diagnostics
3. System Information
4. Storage Diagnostics
5. Run Complete Diagnostics
6. Generate Diagnostic Report
7. Exit
```

Enter the corresponding number to run the desired diagnostic.

### 5. Generate a Diagnostic Report

Select option `6` to generate a text-based diagnostic report.

The report is saved in the `reports/` directory with a timestamped filename.

Example:

```text
reports/
    diagnostic_report_YYYYMMDD_HHMMSS.txt
```

### Running Automated Tests

To execute the complete test suite, run:

```bash
python -m unittest discover -s tests -v
```

## Screenshots

### Network Diagnostics

Displays the results of internet connectivity and DNS resolution checks.



### System Information

Displays basic computer hardware and operating system information.



### Storage Diagnostics

Displays disk capacity, used storage, available space, and storage health status.



### Diagnostic Report Generation

Demonstrates the generation of a timestamped diagnostic report.



## Testing

The project includes automated unit tests using Python's built-in `unittest` framework and mocking.

A total of **17 automated test cases** have been implemented to verify the functionality of the diagnostic modules.

### Test Coverage

| Module              | Test Cases |
| ------------------- | ---------: |
| DNS Diagnostics     |          3 |
| Network Diagnostics |          4 |
| Storage Diagnostics |          4 |
| System Information  |          4 |
| Report Generation   |          2 |
| **Total**           |     **17** |

### Running Tests

Execute the following command from the project directory:

```bash
python -m unittest discover -s tests -v
```

**Test Result:** All 17 test cases passed during the latest test run.

## Limitations

- The application is currently designed for Windows environments.
- Network connectivity checks rely on command-line utilities such as `ping` and `nslookup`.
- Ping failures do not always indicate a complete loss of internet connectivity, as some networks block ICMP requests.
- Storage diagnostics currently check the C: drive only.
- The toolkit identifies potential issues but does not automatically repair them.
- Diagnostic results depend on the availability and successful execution of system commands.

## Future Improvements

- Add automatic troubleshooting suggestions based on diagnostic results.
- Support storage checks for multiple drives.
- Introduce additional network diagnostic capabilities.
- Add a graphical user interface (GUI).
- Support diagnostic report export in PDF format.
- Extend compatibility to Linux and macOS.
- Improve diagnostic reporting with severity levels and recommendations.
