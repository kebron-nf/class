import nmap

scanner = nmap.PortScanner()

target = input("Enter the target hostname or IP address: ").strip()
ports = input("Enter the ports to scan (for example: 22,80,443 or 1-100): ").strip()

result = scanner.scan(target, ports, arguments="-sT -Pn")

print(f"\nScanning {target} on ports {ports}\n")

scan_data = result.get("scan", {})
if not scan_data:
    print("No results returned. Check the target and ensure nmap is installed.")
else:
    for host, data in scan_data.items():
        print(f"Host: {host}")
        tcp_ports = data.get("tcp", {})

        if not tcp_ports:
            print("No TCP ports found.")

        for port, info in sorted(tcp_ports.items()):
            state = info.get("state", "unknown").lower()

            if state == "open":
                print(f"Port {port}: OPEN")
            elif state == "closed":
                print(f"Port {port}: CLOSED")
            elif state == "filtered":
                print(f"Port {port}: FILTERED")
            else:
                print(f"Port {port}: {state.upper()}")