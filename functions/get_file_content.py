import os
from config import character_limit
from google.genai import types

def get_file_content(working_directory, file_path):
    complete_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(complete_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(complete_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(complete_path, "r") as f:
            file_content_string = f.read()
            if len(file_content_string) > character_limit:
                file_content_string = f"{file_content_string[:character_limit]}[... File '{file_path}' truncated at {character_limit} characters]"
            
            return file_content_string
    except Exception as e:
        return f"Error: {e}"
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files content in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file that is being read, relative to the working directory.",
            ),
        },
    ),
)