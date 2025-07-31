# run_python.py

import os
import subprocess
from config import PROCESS_TIMEOUT

def run_python_file(working_directory, file_path, args=[]):

    working_directory_path = os.path.abspath(working_directory)
    file_abs_path = os.path.abspath(os.path.join(working_directory_path, file_path))

    if not file_abs_path.startswith(working_directory_path): 
        print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        return

    if not os.path.exists(file_abs_path): 
        print(f'Error: File "{file_path}" not found.')
        return

    if not file_abs_path.endswith(".py"):
        print(f'Error: "{file_path}" is not a Python file.')
        return

    try: 
        # Run the command using 'uv run' instead of calling python directly
        command = "uv run " + file_path
        for arg in args: 
            command = command + " " + arg
        result = subprocess.run(command, shell=True, cwd=working_directory_path, capture_output=True, check=True, text=True, timeout=PROCESS_TIMEOUT)

        if result.stdout: 
            print(f'STDOUT:\n{result.stdout}')
        elif result.stderr:
            print(f'STDERR:\n{result.stderr}')
        else:
            print("No output produced") 

    except subprocess.TimeoutExpired as e: 
        print(f'Error: The process has exceeded the timeout threshold of {PROCESS_TIMEOUT} seconds and will be killed (this threshold can be changed in config.py)')
    
    except subprocess.CalledProcessError as e: 
        print(f'Process exited with code {e.returncode}')
   
    except subprocess.Exception as e: 
        print(f"Error: executing Python file: {e}")

