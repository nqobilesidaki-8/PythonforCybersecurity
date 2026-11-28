##import modules
import os
import platform

ip_prefix = "192.168.0."
current_os = platform.system().lower()

for octet in range(254):
    ip_address = f"{ip_prefix}{octet + 1}"

    if current_os == "windows":
        command = f"ping -n 1 -w 2000 {ip_address} > NUL 2>&1"
    else:
        command = f"ping -c 1 -W 2 {ip_address} > /dev/null 2>&1"

    exit_code = os.system(command)

    if exit_code == 0:
        print(f"{ip_address} is online")
    else:
        print(f"{ip_address} is offline")