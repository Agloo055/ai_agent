import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    complete_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(complete_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(complete_path):
        return f'Error: File "{file_path}" not found.'
    
    if not complete_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        compiled_args = ["uv", "run", os.path.abspath(complete_path)] + args
        output = subprocess.run(compiled_args, cwd=working_directory, timeout=30, capture_output=True)

        if output == None:
            return "No output produced"

        if output.returncode != 0:
            return f"Process exited with code {output.returncode}"
        
        return f"STDOUT: {output.stdout}\n STDERR: {output.stderr}"

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file that is being run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="List of arguments to pass to the python file being ran. If not provided, passes an empty list of args",
            ),
        },
    ),
)