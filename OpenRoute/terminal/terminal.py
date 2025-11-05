# CLI interface
"""
CLI interface for OpenRoute
"""

from config import settings
from . import commands
import sys

def show_help():
    """
    Display available commands
    """
    print("""
OpenRoute Terminal Commands:
  help                 Show this help message
  add <destination>    Add a new route
  show                 Display all routes
  test <destination>   Test a specific route
  testall              Test all routes
  exit                 Exit the terminal
""")

def main():
    """
    Main terminal loop
    """
    print(f"OpenRoute Terminal - {settings.VERSION}")
    print("Type 'help' to see available commands.\n")

    while True:
        try:
            user_input = input(settings.TERMINAL_PROMPT).strip()
            
            if not user_input:
                continue

            args = user_input.split()
            command = args[0].lower()

            if command == "help":
                show_help()
            elif command == "add" and len(args) == 2:
                commands.add_route(args[1])
            elif command == "show":
                commands.show_routes()
            elif command == "test" and len(args) == 2:
                commands.test_route(args[1])
            elif command == "testall":
                commands.test_all_routes()
            elif command == "exit":
                print("Exiting OpenRoute terminal.")
                sys.exit(0)
            else:
                print("Unknown command. Type 'help' for a list of commands.")

        except KeyboardInterrupt:
            print("\nExiting OpenRoute terminal.")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
