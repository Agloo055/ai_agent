import os

def get_files_info(working_directory, directory="."):

    directory_path = os.path.join(working_directory, directory)
    info = ""

    # print(f"directory: {os.path.abspath(directory)}")
    # print(f"working_directory: {os.path.abspath(working_directory)}")

    if not os.path.abspath(directory_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory_path}" as it is outside the permitted working directory'

    if not os.path.isdir(directory_path):
        return f'Error: "{directory_path}" is not a directory'
    
    try:
        if directory == ".":
            info = "Result for current directory"
        else:
            info = f"Result for '{directory}' directory"

        for content in os.listdir(directory_path):
            content_path = os.path.join(directory_path, content)

            #if os.path.isfile(content) or os.path.isdir(content):
            info += f"\n{content}: file_size={os.path.getsize(content_path)}, is_dir={os.path.isdir(content_path)}"

    except Exception as e:
        return f"Error: {e}"
    
    return info

    # return os.path.join(working_directory, directory_path)