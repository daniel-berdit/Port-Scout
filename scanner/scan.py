# This tool allows you to scan for open ports.
# Input: range of ip addresses and ports

# --------------IMPORTS--------------
import socket
# --------------CONSTANTS--------------
tcp_ports = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 587, 636, 993, 8080, 8443]
# --------------CLASSES--------------

# --------------FUNCTIONS--------------
def scan(ip, port):

    if port == 0:
        # scan all tcp ports
        pass
    # scan with sockets for tcp protocols using sock_stream
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((ip,port))

    socket_fd = sock.fileno()

    if socket_fd == -1:
        print(f"Port closed. Socket FD {socket_fd}")

    elif socket_fd > 0:
        print(f"Port open. Socket FD {socket_fd}")
        socket.close(socket_fd)
    # scan with sockets for udp protocols using sock_dgram
    # 22, 53, 21 ,80 ,443, 25,
    #soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def scan_tcp(ip,port):
    pass

def scan_udp(ip,port):
    pass

