import shutil


def check_storage():

    print("\n========== STORAGE DIAGNOSTICS ==========")

    drive = "C:\\"

    try:
        total, used, free = shutil.disk_usage(drive)

        # Convert bytes into GB
        total_gb = round(total / (1024 ** 3), 2)
        used_gb = round(used / (1024 ** 3), 2)
        free_gb = round(free / (1024 ** 3), 2)

        # Calculate storage usage percentage
        usage_percentage = round((used / total) * 100, 2)

        print("Drive:", drive)
        print("Total Storage:", total_gb, "GB")
        print("Used Storage:", used_gb, "GB")
        print("Free Storage:", free_gb, "GB")
        print("Storage Usage:", usage_percentage, "%")

        # Storage health assessment
        if free_gb < 10:
            print("Storage Status: CRITICAL")

        elif usage_percentage >= 90:
            print("Storage Status: WARNING")

        else:
            print("Storage Status: HEALTHY")

    except OSError as error:
        print("Storage Status: UNAVAILABLE")
        print("Error:", error)


if __name__ == "__main__":
    check_storage()
