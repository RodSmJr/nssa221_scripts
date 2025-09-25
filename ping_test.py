#!/usr/bin/env python3
"""
ping_test.py
Author: Rodney Smith
Date: 2025-09-22
"""
import os
import subprocess

# Function to clear the screen
def clear_screen():
    os.system('clear')

# Function to get default gateway dynamically
def get_default_gateway():
    try:
        result = subprocess.check_output("ip r", shell=True, text=True)
        for line in result.splitlines():
            if line.startswith("default via"):
                return line.split()[2]  # the gateway IP
    except subprocess.CalledProcessError:
        return None
    return None

# Function to ping an address
def ping_test(address, count=4):
    try:
        subprocess.run(["ping", "-c", str(count), address], check=True)
        print(f"\n✅ Connectivity test to {address} succeeded.\n")
    except subprocess.CalledProcessError:
        print(f"\n❌ Connectivity test to {address} failed.\n")
    except FileNotFoundError:
        print("\n❌ 'ping' command not found. Please install 'iputils'.\n")

# Main menu loop
def main():
    while True:
        clear_screen()
        print("==== Network Connectivity Test ====")
        print("1. Display Default Gateway")
        print("2. Test Local Connectivity")
        print("3. Test Remote Connectivity (RIT DNS 129.21.3.17)")
        print("4. Test DNS Resolution (www.google.com)")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            gateway = get_default_gateway()
            if gateway:
                print(f"\nDefault Gateway: {gateway}\n")
            else:
                print("\n❌ Could not determine default gateway.\n")

        elif choice == "2":
            gateway = get_default_gateway()
            if gateway:
                print(f"\nPinging local gateway {gateway}...\n")
                ping_test(gateway)
            else:
                print("\n❌ No default gateway found.\n")

        elif choice == "3":
            print("\nPinging RIT DNS server (129.21.3.17)...\n")
            ping_test("129.21.3.17")

        elif choice == "4":
            print("\nPinging www.google.com...\n")
            ping_test("www.google.com")

        elif choice == "5":
            print("\nExiting. Goodbye!\n")
            break

        else:
            print("\n⚠️ Invalid choice. Please enter a number between 1-5.\n")

        input("Press Enter to continue...")

if __name__ == "__main__":
    main()
