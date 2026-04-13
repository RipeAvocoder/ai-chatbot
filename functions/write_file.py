import os
from google.genai import types

def write_file(working_directory, file_path, content):
    working_directory_abs = os.path.abspath(working_directory)


    if os.path.isabs(file_path):
        target_file = os.path.abspath(os.path.normpath(file_path))
    else:
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

    valid_file_path = (
        os.path.commonpath([working_directory_abs, target_file])
        == working_directory_abs
    )

    if not valid_file_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    elif os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    else:
        try:
          os.makedirs(os.path.dirname(target_file), exist_ok=True)
          with open(target_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception as e:
           return f"Error: {str(e)}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes files",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to write to",
            ),
            "content": types.Schema(
               type=types.Type.STRING,
               description="content to write"
            )
        },
    ),
)
