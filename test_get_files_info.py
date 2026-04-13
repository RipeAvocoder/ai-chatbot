from functions.get_files_info import get_files_info

current_result = get_files_info("calculator", ".")
print("Result for current directory: ")
print(current_result)

# Result for current directory:
#   - main.py: file_size=719 bytes, is_dir=False
#   - tests.py: file_size=1331 bytes, is_dir=False
#   - pkg: file_size=44 bytes, is_dir=True

pkg_result = get_files_info("calculator", "pkg")
print("Result for pkg directory")
print(pkg_result)

bin_result = get_files_info("calculator", "/bin")
print("Results for /bin directory")
print(bin_result)

parent_result = get_files_info("calculator", "../")
print("Results for parent directory")
print(parent_result)
