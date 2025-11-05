# Network functions
"""
Network operations for OpenRoute
"""

import subprocess
import socket
from config import settings

def ping(host: str, count: int = 4, timeout: int = settings.DEFAULT_TIMEOUT) -> bool:
    """
    Ping a host to check connectivity.
    Returns True if host is reachable, False otherwise.
    """
    try:
        # Use system ping command
        command = ["ping", "-c", str(count), "-W", str(timeout), host]
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.returncode == 0
    except Exception as e:
        print(f"Error pinging {host}: {e}")
        return False


def check_port(host: str, port: int = settings.DEFAULT_PORT, timeout: int = settings.DEFAULT_TIMEOUT) -> bool:
    """
    Check if a TCP port is open on a host.
    Returns True if port is open, False otherwise.
    """
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False


def traceroute(host: str, max_hops: int = settings.MAX_HOPS) -> list:
    """
    Perform a basic traceroute to a host.
    Returns a list of hops (IP addresses or hostnames).
    """
    hops = []
    try:
        command = ["traceroute", "-m", str(max_hops), host]
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        for line in result.stdout.splitlines()[1:]:
            parts = line.split()
            if parts:
                hops.append(parts[1])  # usually the IP address
    except Exception as e:
        print(f"Error performing traceroute to {host}: {e}")
    return hops
