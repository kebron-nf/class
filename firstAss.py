import socket

def scan_port(target, port):
    socket_obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      
    socket.setdefaulttimeout(1)
    
    result = socket_obj.connect_ex((target, port))
   
    if result == 0:
        print(f"Port {port} is open on {target}.")
    else:
        print(f"Port {port} is closed on {target}.")
    
    socket_obj.close()
    
def main():
    
    target = input("Enter the target hostname or IP address: ")
    port = int(input("Enter the port number to scan: "))
    
    print(f"Scanning port {port} on {target}...")
    
    scan_port(target, port)
    
    print("Port scanning completed.")
    
main()