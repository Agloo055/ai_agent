import os
from google.genai import types

def write_file(working_directory, file_path, content):
    complete_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(complete_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    try:
        temp_directs = complete_path.rsplit('/', 1)
        if not os.path.exists(temp_directs[0]):
            os.makedirs(temp_directs[0])
    except Exception as e:
        return f"Error: {e}"
    
    
    try:
        with open(complete_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file in the specified directory, constrained to the working directory. Creates directories if needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file that is being written, relative to the working directory. That file doesn't need to exist at time of call.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that is being written to the file.",
            ),
        },
    ),
)