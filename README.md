# Mini Port Scanner

A lightweight, multithreaded TCP port scanner built from scratch using Python's `socket` library — created to learn networking fundamentals and how tools like Nmap work under the hood.

## Features
- Multithreaded scanning for speed
- Custom port range selection
- Common service name detection (FTP, SSH, HTTP, etc.)
- Hostname resolution support

## Usage

```bash
python port_scanner.py
```

You'll be prompted for:
- Target IP or hostname
- Port range (default: 1-1024)
- Number of threads (default: 100)

## Example

```
Enter target IP/Hostname: 127.0.0.1
Port range (e.g. 1-1024, press Enter for default):
Number of threads (default 100):

[*] Starting scan: 127.0.0.1 (127.0.0.1)
[*] Port range: 1-1024

[+] Port 22     OPEN   (SSH)
[+] Port 80     OPEN   (HTTP)

[*] Scan complete. Found 2 open port(s).
```

## Disclaimer

This tool is for educational purposes only. Only scan systems you own or have explicit written permission to test. Unauthorized port scanning may be illegal in your jurisdiction.

## Requirements
- Python 3.x (no external dependencies)
