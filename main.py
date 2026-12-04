
from diagnostics.network import run_network_diagnostics
from diagnostics.dns import check_dns_resolution
from diagnostics.system import get_system_information
from diagnostics.storage import check_storage
from diagnostics.report import generate_report


def display_menu():

    print("\n" + "=" * 45)
    print("       PC TROUBLESHOOTING TOOLKIT")
    print("=" * 45)

    print("\n1. Network Diagnostics")
    print("2. DNS Diagnostics")
    print("3. System Information")
    print("4. Storage Diagnostics")
    print("5. Run Complete Diagnostics")
    print("6. Generate Diagnostic Report")
    print("7. Exit")


def main():

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            run_network_diagnostics()

        elif choice == "2":
            domain = input("Enter domain (default: google.com): ")
            domain = domain.strip() or "google.com"
            check_dns_resolution(domain)

        elif choice == "3":
            get_system_information()

        elif choice == "4":
            check_storage()

        elif choice == "5":
            run_network_diagnostics()
            check_dns_resolution()
            get_system_information()
            check_storage()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            print("\nThank you for using PC Troubleshooting Toolkit!")
            break

        elif choice == "":
            print("\nNo input detected! Please enter a number between 1 and 7.")

        else:
            print("\nInvalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
