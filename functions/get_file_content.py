# get_file_content.py

import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path): 

    working_directory_path = os.path.abspath(working_directory)
    file_abs_path = os.path.abspath(os.path.join(working_directory_path, file_path))

    if not file_abs_path.startswith(working_directory_path): 
        print(f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        return

    if not os.path.isfile(file_abs_path): 
        print(f'Error: File not found or is not a regular file: "{file_path}"')
        return

    with open(file_abs_path, "r") as f: 
        file_content_string = f.read(MAX_CHARS)

    print(file_content_string)
