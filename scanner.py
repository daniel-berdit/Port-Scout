# This tool allows you to scan for open ports.
# Input: range of ip addresses and ports

# --------------IMPORTS--------------
import socket
# --------------CONSTANTS--------------
tcp_ports = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 587, 636, 993, 8080, 8443]
# --------------CLASSES--------------

# --------------FUNCTIONS--------------
def scan(ip, port):
    # scan with sockets for tcp protocols using sock_stream
    # scan with sockets for udp protocols using sock_dgram
    # 22, 53, 21 ,80 ,443, 25,
    #soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    pass

