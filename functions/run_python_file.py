import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found'

    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a python file'

    try:
        cmd = ["python", full_path] + args
        completed = subprocess.run(cmd, timeout=30, capture_output=True)
        return f"STDOUT:\n{completed.stdout.decode()}\n\nSTDERR:\n{completed.stderr.decode()}"

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python script, and returns the output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The Python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional arguments to pass to the Python script.",
            ),
        },
        required=["file_path"],
    ),
)
