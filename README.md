
# Port Status Checker

## Project Overview

The Port Status Checker is a Python-based networking tool that checks whether TCP ports on a specified host are open or closed.

It helps users understand basic network connectivity and identify services that may be listening on specific ports.

## Features

- Checks individual TCP ports.
- Supports scanning a range of ports.
- Limits port-range checks to a maximum of 100 ports.
- Identifies open and closed ports.
- Handles invalid hostnames and port inputs.
- Uses socket programming to test TCP connections.

## Technologies Used

- Python 3
- Socket library

## Installation and Usage

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the program:

```bash
python port_checker.py
```

6. Enter a hostname or IP address.
7. Enter a port number or a port range.

Example:

```text
Enter a hostname or IP address: 127.0.0.1
Enter a port or range: 8000
```

## Testing

The program was tested using a local web server.

| Test | Expected Result | Actual Result |
|---|---|---|
| Port 8000 with server running | Open | Open |
| Port 8000 with server stopped | Closed | Closed |
| Invalid hostname | Error message | Error message |
| Port 22 | Open or Closed | Closed |
| Port 80 | Open or Closed | Closed |
| Port 443 | Open or Closed | Closed |

## Common Port Information

| Port | Service | Description |
|---|---|---|
| 22 | SSH | Secure remote access |
| 80 | HTTP | Standard web traffic |
| 443 | HTTPS | Secure web traffic |

## How It Works

The program uses Python's socket library to establish TCP connections to specified ports.

If a connection succeeds, the port is reported as Open. If the connection fails or times out, it is reported as Closed.

## Safety and Responsible Use

This tool is intended for educational purposes and authorized testing.

Only scan systems and networks you own or have explicit permission to test.

## Conclusion

This project demonstrates basic Python socket programming, TCP port checking, network troubleshooting, and input validation.
