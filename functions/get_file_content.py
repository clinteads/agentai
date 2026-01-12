from config import MAX_CHARS
import os
from google.genai import types

def get_file_content(working_directory, file_path):
    # print(working_directory, file_path)
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        # print(target_dir)
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    except TypeError:
        return "Error: TypeError"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=['working_directory','file_path'],
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path" : types.Schema(
                type=types.Type.STRING,
                description="File name to read the contents from relative to working_directory."
            )
        },
    ),
)