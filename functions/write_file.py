import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir = os.path.abspath(working_directory)

    # Resolve file_path relative to working_dir
    candidate = (
        os.path.abspath(file_path)
        if os.path.isabs(file_path)
        else os.path.abspath(os.path.join(working_dir, file_path))
    )

    # Ensure candidate is inside working_dir
    try:
        common = os.path.commonpath([working_dir, candidate])
    except ValueError:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if common != working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # Ensure it's not a directory
    if os.path.isdir(candidate):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    # Ensure parent directory exists
    parent = os.path.dirname(candidate)
    os.makedirs(parent, exist_ok=True)

    # Write the file
    try:
        with open(candidate, "w", encoding="utf-8") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Failed to write to "{file_path}": {e}'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


