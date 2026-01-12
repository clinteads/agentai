import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs  
        parent_dir = os.path.dirname(target_dir)  
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(parent_dir, exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        # print(e)
        return f'Error: writing to file: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes contents into a file",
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
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that is to be saved in the file"
            )
        },
    ),
)