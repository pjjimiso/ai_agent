# test.py

from functions.get_files_info import get_files_info

# Perform tests
get_files_info("calculator", ".")
get_files_info("calculator", "pkg")
get_files_info("calculator", "/bin")
get_files_info("calculator", "../")
