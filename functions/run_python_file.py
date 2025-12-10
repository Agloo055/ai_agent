import os
import subprocess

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