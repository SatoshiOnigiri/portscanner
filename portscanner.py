import socket

def port_scan(target_host, target_port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target_host, target_port))
        if result == 0:
            print(f"Port {target_port} is open")
        sock.close()
    except socket.gaierror:
        print("Hostname could not be resolved.")
    except socket.error:
        print("Could not connect to server.")

if __name__ == "__main__":
    target_host = input("Enter target host: ")
    target_port = int(input("Enter target port: "))
    port_scan(target_host, target_port)
