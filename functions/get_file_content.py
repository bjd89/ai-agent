import os

MAX_CHARS = 10000

def get_file_content(working_directory: str, file_path: str) -> str:
    # Normalize paths
    working_dir = os.path.abspath(working_directory)
    # Resolve file_path whether it's absolute or relative
    candidate = os.path.abspath(file_path) if os.path.isabs(file_path) else os.path.abspath(os.path.join(working_dir, file_path))

    # Ensure candidate is inside working_dir
    try:
        common = os.path.commonpath([working_dir, candidate])
    except ValueError:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if common != working_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    # Ensure it's a regular file
    if not os.path.isfile(candidate):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    # Read file safely and handle truncation
    try:
        with open(candidate, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            # If file is longer than MAX_CHARS, indicate truncation and return truncated content
            if len(content) == MAX_CHARS:
                return content + f'\n[..File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f'Error: Failed to read "{file_path}": {e}'



schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}
