import os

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