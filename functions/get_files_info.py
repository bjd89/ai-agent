import os

def get_files_info(working_directory: str, directory: str=".") -> str:
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, directory))
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if not valid_target_dir:
            return f'Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'



        lines = []
        for file in os.listdir(target_dir):
            full_path = os.path.join(target_dir, file)
            file_size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)

            line = f"- {file}: file_size={file_size} bytes, is_dir={is_dir}"

            lines.append(line)
        return "\n".join(lines)


    except Exception as e:
        return f"Error detected: {e}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
