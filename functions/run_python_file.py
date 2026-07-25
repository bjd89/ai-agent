import os
import subprocess
from typing import List


def run_python_file(
    working_directory: str, file_path: str, args: List[str] | None = None
) -> str:
    try:
        # Resolve working directory absolute path
        working_dir_abs = os.path.abspath(working_directory)

        # Combine working directory and the provided file_path, then resolve
        candidate_path = os.path.join(working_directory, file_path)
        absolute_file_path = os.path.abspath(candidate_path)

        # Ensure the resolved file is inside the permitted working directory
        try:
            common = os.path.commonpath([working_dir_abs, absolute_file_path])
        except ValueError:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if common != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Ensure the caller-provided file_path looks like a Python file
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # Ensure file exists and is a regular file
        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # Build command
        command = ["python", absolute_file_path]
        if args:
            command.extend(args)

        # Run subprocess
        completed = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output_parts: List[str] = []

        # Include exit code message if non-zero
        if completed.returncode != 0:
            output_parts.append(f"Process exited with code {completed.returncode}")

        stdout_text = completed.stdout or ""
        stderr_text = completed.stderr or ""

        if not stdout_text and not stderr_text:
            output_parts.append("No output produced")
        else:
            if stdout_text:
                output_parts.append(f"STDOUT: {stdout_text}")
            if stderr_text:
                output_parts.append(f"STDERR: {stderr_text}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"




schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}
