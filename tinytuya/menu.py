#!/usr/bin/env python3
import json
import os
from pathlib import Path
import subprocess
import sys

DATA = Path("/data")
FILES = ("tinytuya.json", "devices.json", "snapshot.json", "tuya-raw.json")
HELP = """LOCAL SCAN: No account required. Finds broadcasting devices, including IDs,
IP addresses, product IDs where advertised, and protocol versions.
A scan does not recover unknown local keys.

TUYA LOCAL: Try SmartLife cloud-assisted setup first if adding a device.
In Smart Life, find Settings > Account and Security > User Code.
Enter that code in Tuya Local and scan its login QR code with your phone.
No developer project is required for that workflow.
https://github.com/make-all/tuya-local

CLOUD WIZARD: For bulk local keys, create a developer project at
https://iot.tuya.com/ and link the owner's Smart Life account via QR code.
Choose the matching data center and authorize IoT Core and Authorization.
Project Overview supplies Access ID (API key) and Access Secret.
These are NOT your Smart Life email/password or User Code.
Have a sample device ID ready (or enter scan when prompted).
See https://github.com/jasonacox/tinytuya#setup-wizard---getting-local-keys
for current portal instructions. Re-pairing may change local keys.

Manual Tuya Local setup needs a device ID, IP/hostname and local key.
Try automatic protocol selection. Stop this utility when finished.
Saved files and terminal output can contain secrets; do not share them."""

def command(*args):
    try:
        result = subprocess.run([sys.executable, "-m", "tinytuya", *args])
        if result.returncode:
            print("Command exited with status", result.returncode)
    except KeyboardInterrupt:
        print("\nCancelled.")

def read_devices(filename):
    try:
        data = json.loads((DATA / filename).read_text())
        if isinstance(data, dict):
            data = data.get("devices", [])
        return [d for d in data if isinstance(d, dict)] if isinstance(data, list) else []
    except (OSError, ValueError):
        return []

def show(keys=False):
    cloud = read_devices("devices.json")
    scan = read_devices("snapshot.json")
    devices = {}
    for d in cloud + scan:
        identity = d.get("id") or d.get("gwId")
        if identity:
            target = devices.setdefault(identity, {})
            target.update({k: v for k, v in d.items() if v not in (None, "")})
    if not devices:
        print("No saved devices. Run a scan or wizard first.")
    for identity, d in devices.items():
        print(f"{d.get('name') or 'Unknown Device'} | ID: {identity} | IP: {d.get('ip', '?')} | Protocol: {d.get('ver') or d.get('version') or '?'} | Product: {d.get('product_id') or d.get('productKey') or '?'}")
        if keys:
            print("  Local key:", d.get("key") or d.get("local_key") or "(not available)")

def main():
    os.chdir(DATA)
    os.umask(0o077)
    build = Path("/etc/tinytuya-build").read_text().splitlines()[0]
    indicator = " [DEV]" if "-dev" in build else ""
    while True:
        try:
            print(f"""\n=== Prickly Guy HA Tools | {build}{indicator} ===
1. Scan local network (no developer account)
2. Cloud wizard (developer API key and secret required)
3. View saved devices (without keys)
4. View saved local keys
5. Setup instructions / Tuya Local help
6. Clear saved TinyTuya data
7. Advanced terminal
8. About / Build information
0. Exit""")
            choice = input("Selection: ").strip()
            if choice == "1":
                print("No developer account required. Discovers IDs, IPs, product IDs and protocol versions where advertised. Unknown local keys cannot be recovered by scanning.")
                command("scan")
            elif choice == "2":
                print(HELP)
                if input("Start wizard? [y/N] ").lower() == "y":
                    command("wizard")
            elif choice == "3":
                show()
            elif choice == "4":
                if input("Display sensitive keys in terminal? [y/N] ").lower() == "y":
                    show(True)
            elif choice == "5":
                print(HELP)
            elif choice == "6":
                print("Delete only: " + ", ".join(FILES))
                if input("Type DELETE to confirm: ") == "DELETE":
                    for name in FILES:
                        try:
                            (DATA / name).unlink(missing_ok=True)
                        except OSError as exc:
                            print(f"Could not remove {name}: {exc}")
                    print("Cleanup finished. Existing backups and terminal history are not erased.")
            elif choice == "7":
                print("Type exit to return to the menu.")
                subprocess.run(["/bin/bash", "--noprofile", "--norc"])
            elif choice == "8":
                print(Path("/etc/tinytuya-build").read_text())
                print(sys.version)
                command("version")
            elif choice == "0":
                return
            else:
                print("Choose 0-8.")
        except KeyboardInterrupt:
            print("\nCancelled.")
        except EOFError:
            return

if __name__ == "__main__":
    main()
