import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

    valid_file_path = (
        os.path.commonpath([working_directory_abs, target_file])
        == working_directory_abs
    )

    if not valid_file_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    elif not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    else:
        try:
          command = ["python", target_file]

          if args is not None:
            command.extend(args)

          result = subprocess.run(
            command,
            cwd=working_directory_abs,
            capture_output=True,
            text=True,
            timeout=30
            )

          output = []
          if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
          elif not result.stderr and not result.stdout:
            output.append("No output produced")
          else:
            output.append(f"STDOUT: {result.stdout}, STDERR: {result.stderr}")

          return "\n".join(output)

        except Exception as e:
            return f"Error: executing Python file: {(e)}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of command-line arguments to pass to the Python file",
            ),
        },
    ),
)
