
import socket


def check_port(host, port):
    """Check whether a TCP port is open or closed."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((host, port))

            if result == 0:
                return "Open"
            return "Closed"

    except socket.gaierror:
        return "Error: Hostname could not be resolved"
    except ValueError:
        return "Error: Invalid port number"
    except OSError as error:
        return f"Error: {error}"


def main():
    print("PORT STATUS CHECKER")
    print("-------------------")

    host = input("Enter a hostname or IP address: ").strip()

    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print("Error: Hostname could not be resolved.")
        return

    port_input = input("Enter a port or range (example: 80 or 20-25): ")

    try:
        if "-" in port_input:
            start_port, end_port = map(int, port_input.split("-"))

            if start_port < 1 or end_port > 65535 or start_port > end_port:
                print("Invalid port range.")
                return

            if end_port - start_port + 1 > 100:
                print("Please enter a range of 100 ports or fewer.")
                return

            ports = range(start_port, end_port + 1)

        else:
            port = int(port_input)

            if port < 1 or port > 65535:
                print("Port must be between 1 and 65535.")
                return

            ports = [port]

    except ValueError:
        print("Invalid input. Enter a port number or a range such as 20-25.")
        return

    print(f"\nChecking ports on {host}...")

    for port in ports:
        status = check_port(host, port)
        print(f"Port {port}: {status}")


if __name__ == "__main__":
    main()
