import os
from google.genai import types


def get_file_info(base_path, filename):
    full_path = os.path.join(base_path, filename)
    is_dir = os.path.isdir(full_path)
    size = os.path.getsize(full_path)
    return f" - {filename}: file_size={size}, is_dir={is_dir}"


def get_files_info(working_directory, directory="."):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, directory))

    if not full_path.startswith(working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        return f'Error: Cannot list "{directory}", the directory does not exist'

    try:
        files = os.listdir(full_path)
        return "\n".join(get_file_info(full_path, file) for file in files)
    except Exception as e:
        return f'Error listing directory "{directory}": {e}'


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, use the current directory '.'",
            ),
        },
        required=["directory"],
    ),
)

