# This tool allows you to scan for open ports.
# Input: range of ip addresses and ports

# --------------CONSTANTS   --------------
ARGC = 3
# --------------IMPORTS--------------
import sys
# --------------FUNCTIONS--------------

#get user input for port ip address ranges (currently only supports single ip address and port. will expand functionality later)
# current format: -p __ -ip __.__.__.__
def main():
    # get user input for port ip address ranges (currently only supports single ip address port. will expand functionality later)
    # current format: <ip> <port>
    if len(sys.argv) != ARGC:
        print("Usage: python3 main.py <ip> <port>")
        exit(1)

    ip = sys.argv[1]
    port = int(sys.argv[2])






if __name__ == '__main__':
    main()

