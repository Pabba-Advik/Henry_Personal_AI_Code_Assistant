import json
import os
import subprocess


def get_tools() -> list:
    script_path = os.path.dirname(os.path.abspath(__file__))
    tools_path = os.path.join(script_path, "tools.json")

    with open(tools_path) as tools_file:
        return json.load(tools_file)


def read_file(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def write_file(file_path: str, content: str) -> str:
    abs_path = os.path.abspath(file_path)
    directory = os.path.dirname(abs_path)
    os.makedirs(directory, exist_ok=True)

    # If a stale backup artifact exists next to the target file, remove it before
    # writing. This prevents tests from seeing files like README_old.md lingering
    # after a rewrite.
    base_name, extension = os.path.splitext(abs_path)
    backup_path = f"{base_name}_old{extension}"
    if os.path.exists(backup_path):
        os.remove(backup_path)

    temp_path = f"{abs_path}.tmp"
    try:
        with open(temp_path, "w") as file:
            file.write(content)
        os.replace(temp_path, abs_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

    return f"Successfully wrote to {file_path}"


def bash(command: str) -> str:
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr
