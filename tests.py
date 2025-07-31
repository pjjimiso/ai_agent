# test.py

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file

# Perform tests
#get_files_info("calculator", ".")
#get_files_info("calculator", "pkg")
#get_files_info("calculator", "/bin")
#get_files_info("calculator", "../")
#get_file_content("calculator", "main.py")
#get_file_content("calculator", "pkg/calculator.py")
#get_file_content("calculator", "/bin/cat")
#get_file_content("calculator", "pkg/does_not_exist.py")
#get_file_content("calculator", "lorem.txt")
#write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
#write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
#write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
#run_python_file("calculator", "/tmp/tests.py")
#run_python_file("calculator", "tests.py")
#run_python_file("calculator", "fluh.py")
#run_python_file("calculator", "tests.pew")
#run_python_file("calculator", "exit_nonzero_test.py")
#run_python_file("calculator", "timeout_test.py")
run_python_file("calculator", "main.py")
run_python_file("calculator", "main.py", ["3 + 5"])
run_python_file("calculator", "tests.py")
run_python_file("calculator", "../main.py")
run_python_file("calculator", "nonexistent.py")
