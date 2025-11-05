# Utility functions
"""
Utility functions for OpenRoute
"""

import datetime
from config import settings

def log_message(message: str, level: str = "INFO"):
    """
    Logs a message to the log file defined in settings.py
    """
    if level not in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
        level = "INFO"
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{level}] {message}\n"
    
    try:
        with open(settings.LOG_FILE, "a") as f:
            f.write(log_entry)
    except Exception as e:
        print(f"Failed to write to log file: {e}")


def format_hops(hops: list) -> str:
    """
    Converts a list of hops to a nicely formatted string
    """
    if not hops:
        return "No hops recorded"
    return " -> ".join(hops)


def validate_ip(ip: str) -> bool:
    """
    Simple IPv4 validation
    """
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
    return True
