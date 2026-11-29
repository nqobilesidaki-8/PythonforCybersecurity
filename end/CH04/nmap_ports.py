import nmap

target_ip = "127.0.0.1"
port_start = 75
port_end = 100

scanner = nmap.PortScanner()

print("Scanning {0}".format(target_ip))

for port in range(port_start, port_end + 1):
    scanner.scan(target_ip, str(port))
    port_status = scanner[target_ip]['tcp'][port]['state']
    print("Port {0}: {1}".format(port, port_status))



