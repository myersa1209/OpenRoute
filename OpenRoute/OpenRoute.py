# OpenRoute v10.0 main file
"""
OpenRoute v10.0 main entry point
"""

from config import settings
from terminal.terminal import main as launch_terminal

def main():
    print(f"OpenRoute {settings.VERSION} made by {settings.AUTHOR}\n")
    launch_terminal()

if __name__ == "__main__":
    main()
