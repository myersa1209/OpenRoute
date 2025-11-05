import os

# Define folder structure
folders = [
    "OpenRoute",
    "OpenRoute/config",
    "OpenRoute/core",
    "OpenRoute/terminal",
    "OpenRoute/logs",
    "OpenRoute/tests"
]

# Define files to create in each folder
files = {
    "OpenRoute/OpenRoute.py": "# OpenRoute v10.0 main file\n",
    "OpenRoute/README.md": "# OpenRoute Project\n",
    "OpenRoute/requirements.txt": "",
    "OpenRoute/config/settings.py": "# Configuration settings\n",
    "OpenRoute/core/__init__.py": "",
    "OpenRoute/core/router.py": "# Router logic\n",
    "OpenRoute/core/network.py": "# Network functions\n",
    "OpenRoute/core/utils.py": "# Utility functions\n",
    "OpenRoute/terminal/__init__.py": "",
    "OpenRoute/terminal/terminal.py": "# CLI interface\n",
    "OpenRoute/terminal/commands.py": "# Terminal commands\n",
    "OpenRoute/logs/openroute.log": "",
    "OpenRoute/tests/__init__.py": "",
    "OpenRoute/tests/test_router.py": "# Test router logic\n",
    "OpenRoute/tests/test_network.py": "# Test network functions\n"
}

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file_path, content in files.items():
    with open(file_path, "w") as f:
        f.write(content)

print("OpenRoute folder structure created successfully.")
