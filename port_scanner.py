#!/usr/bin/env python3
"""
Mini Port Scanner
A basic TCP port scanner built with socket programming.
Use only against your own machine or targets you have explicit permission to scan.
"""

import socket
import sys
import threading
from datetime import datetime
from queue import Queue

# Common port -> service name map
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 3306: "MySQL", 3389: "RDP", 8080: "HTTP-Proxy"
}

print_lock = threading.Lock()
open_ports = []


def scan_port(target, port, timeout):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((target, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            with print_lock:
                print(f"[+] Port {port:<6} OPEN   ({service})")
            open_ports.append(port)
    except socket.error:
        pass
    finally:
        sock.close()


def worker(target, q, timeout):
    while not q.empty():
        port = q.get()
        scan_port(target, port, timeout)
        q.task_done()


def resolve_target(host):
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[!] Could not resolve hostname: {host}")
        sys.exit(1)


def main():
    print("=" * 50)
    print("      Mini Port Scanner (Educational)")
    print("=" * 50)

    target_input = input("Enter target IP/Hostname: ").strip()
    target = resolve_target(target_input)

    port_range = input("Port range (e.g. 1-1024, press Enter for default): ").strip()
    if port_range == "":
        start_port, end_port = 1, 1024
    else:
        try:
            start_port, end_port = map(int, port_range.split("-"))
        except ValueError:
            print("[!] Invalid format, using default 1-1024")
            start_port, end_port = 1, 1024

    threads_input = input("Number of threads (default 100): ").strip()
    thread_count = int(threads_input) if threads_input.isdigit() else 100

    print(f"\n[*] Starting scan: {target} ({target_input})")
    print(f"[*] Port range: {start_port}-{end_port}")
    print(f"[*] Time: {datetime.now()}\n")

    q = Queue()
    for port in range(start_port, end_port + 1):
        q.put(port)

    start_time = datetime.now()
    threads = []
    for _ in range(thread_count):
        t = threading.Thread(target=worker, args=(target, q, 0.5))
        t.daemon = True
        t.start()
        threads.append(t)

    q.join()
    duration = (datetime.now() - start_time).total_seconds()

    print(f"\n[*] Scan complete. Found {len(open_ports)} open port(s).")
    print(f"[*] Time taken: {duration:.2f} seconds")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted (Ctrl+C)")
        sys.exit(0)
