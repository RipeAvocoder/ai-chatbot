import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):

    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

    valid_file_path = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs

    if not valid_file_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_file):
      return f'Error: File not found or is not a regular file: "{file_path}"'
    else:
      try:
        with open(target_file, "r") as f:
          content = f.read(MAX_CHARS)
          if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
      except Exception as e:
        return f"Error: {str(e)}"

    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get info of file content",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
