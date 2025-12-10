import os
from config import character_limit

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
    
