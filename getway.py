import socket
import ipaddress
import subprocess


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip


def get_gateway_ip():
    try:
        output = subprocess.check_output(["ip", "route"], text=True)
        for line in output.splitlines():
            if "default" in line:
                parts = line.split()
                return parts[2]
    except Exception:
        try:
            output = subprocess.check_output(["route", "-n"], text=True)
            for line in output.splitlines():
                if "UG" in line or "UGD" in line:
                    parts = line.split()
                    return parts[1]
        except Exception:
            return "Gateway not found"
    return "Gateway not found"


def get_ip_class(ip):
    ip_obj = ipaddress.ip_address(ip)
    first = int(str(ip_obj).split(".")[0])

    if 1 <= first <= 126:
        return "Class A"
    elif 128 <= first <= 191:
        return "Class B"
    elif 192 <= first <= 223:
        return "Class C"
    elif 224 <= first <= 239:
        return "Class D"
    elif 240 <= first <= 255:
        return "Class E"
    else:
        return "Invalid IP"


user_ip = input("Enter an IP address to check: ").strip()

try:
    ipaddress.ip_address(user_ip)
except ValueError:
    print("Invalid IP address. Please enter a valid IPv4 address.")
    exit()

local_ip = get_local_ip()
gateway = get_gateway_ip()
ip_class = get_ip_class(user_ip)

print("\nEntered IP:", user_ip)
print("Your local IP:", local_ip)
print("Gateway IP:", gateway)
print("IP Class:", ip_class)