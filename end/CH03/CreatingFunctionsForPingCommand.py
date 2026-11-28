import os
import platform

##defines a function to ping an IP address
def ping_ip(ip_address):
    current_os = platform.system().lower()

    if current_os == "windows":
        command = f"ping -n 1 -w 2000 {ip_address} > NUL 2>&1"
    else:
        command = f"ping -c 1 -W 2 {ip_address} > /dev/null 2>&1"

    exit_code = os.system(command)
    return exit_code == 0  # Returns True if the ping was successful, False otherwise

ip_prefix = "192.168.0."

for octet in range(254):
    ip_address = f"{ip_prefix}{octet + 1}"
    exit_code = ping_ip(ip_address)
    print(f"{ip_address}: {exit_code}")  # Prints True if online, False if offline

    