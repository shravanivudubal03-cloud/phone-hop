
"""Command-line interface for phonehop."""

import argparse
import shutil
import subprocess
import sys


def doctor():
    """Check ADB installation and connected Android devices."""
    adb_path = shutil.which("adb")

    if adb_path is None:
        print("ERROR: ADB is not installed.")
        print("Install Android Platform Tools first.")
        return 3

    print(f"ADB found: {adb_path}")

    try:
        result = subprocess.run(
            [adb_path, "devices", "-l"],
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )
    except subprocess.TimeoutExpired:
        print("ERROR: ADB command timed out.")
        return 1

    if result.returncode != 0:
        print("ERROR: Could not check ADB devices.")
        print(result.stderr)
        return 1

    print(result.stdout)

    devices = [
        line for line in result.stdout.splitlines()[1:]
        if line.strip()
    ]

    authorized = [
        line for line in devices
        if len(line.split()) >= 2
        and line.split()[1] == "device"
    ]

    if authorized:
        print(f"SUCCESS: Found {len(authorized)} authorized connection(s).")
        return 0

    print("No authorized phone found.")
    print("Check Wireless debugging and phone authorization.")
    return 4


def main():
    """Run the phonehop command-line application."""
    parser = argparse.ArgumentParser(
        prog="phonehop",
        description="Safely check Android ADB connections.",
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "doctor",
        help="Check ADB and Android phone connection.",
    )

    args = parser.parse_args()

    if args.command == "doctor":
        return doctor()

    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
