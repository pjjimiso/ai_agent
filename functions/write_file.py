# write_file.py

import os

def write_file(working_directory, file_path, content):
    
    working_directory_path = os.path.abspath(working_directory)
    file_abs_path = os.path.abspath(os.path.join(working_directory_path, file_path))

    if not file_abs_path.startswith(working_directory_path): 
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        return

    if not os.path.exists(file_abs_path): 
        os.makedirs(file_abs_path)

    try:
        with open(file_abs_path, "w") as f: 
            f.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except IOError as e:
        print(f"File write failed: {e}")
