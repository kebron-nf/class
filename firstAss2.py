import socket

def scan_port(target, port):
    socket_obj = None
    try:
        socket_obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket_obj.settimeout(1)
        result = socket_obj.connect_ex((target, port))
        
        if result == 0:
            print(f"Port {port} is open on {target}.")
        else:
            print(f"Port {port} is closed on {target}.")
        
    except Exception as e:
        print(f"Error scanning port {port} on {target}: {e}")
        
    finally: 
        if socket_obj is not None:
           socket_obj.close()
           
def main():
    
    target = input("Enter the target hostname or IP address: ")
    starting_port = int(input("Enter the starting port number to scan: "))
    ending_port = int(input("Enter the ending port number to scan: "))
    print(f"Scanning ports {starting_port} to {ending_port} on {target}...")
    
    for port in range(starting_port, ending_port + 1):
        scan_port(target, port)
            
    print("Port scanning completed.")
main()