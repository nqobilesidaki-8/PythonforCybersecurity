import os
import platform

from click import command


def import_addresses():
    addresses = []
    address_file = open("start/CH04/ips.txt", "r")

    for line in address_file:
        address = line.strip()
        if address:
            addresses.append(address)
    address_file.close()
    return addresses

def ping_address(ip_address):
    current_os = platform.system().lower()

    if current_os == "windows":
        command = f"ping -n 1 -w 2000 {ip_address} > NUL 2>&1"
    else:
        command = f"ping -c 1 -W 2 {ip_address} > /dev/null 2>&1"

    return os.system(command)

def write_log(ip_address, exit_code):
    log_file = open("ping_log.txt", "a")
    log_file.write("{0}: {1}\n".format(ip_address, exit_code))
    log_file.close()

addresses = import_addresses()

for ip in addresses:
        exit_code = ping_address(ip)
        write_log(ip, exit_code)
        print("{0}: {1}".format(ip, exit_code))
