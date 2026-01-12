import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        # print(target_dir)
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ['python', target_dir]
        if args:
            command.extend(args)
        
        command_status = subprocess.run(command,text=True, timeout=30, capture_output=True, cwd=working_dir_abs)
        output = []
        if command_status.returncode != 0:
            output.append(f'Process exited with code {command_status.returncode}')
        if len(command_status.stdout) == 0 and len(command_status.stderr) == 0:
            output.append("No output produced")
        if len(command_status.stdout) != 0 :
            output.append(f'STDOUT: {command_status.stdout}')  
        if len(command_status.stderr) != 0 :
            output.append(f'STDERR: {command_status.stderr}')   

        return "\n".join(output) 
    except Exception as e:
        return f"Error: executing Python file: {e}"     


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file",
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
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of argument to pass to the python script"            
            )
        },
    ),
)