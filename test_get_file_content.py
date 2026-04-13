from functions.get_file_content import get_file_content

main_result = get_file_content("calculator", "main.py")
print("Printing results of main")
print(main_result)

pkg_result = get_file_content("calculator", "pkg/calculator.py")
print("Printing results of pkg")
print(pkg_result)

bin_result = get_file_content("calculator", "/bin/cat")
print("Printing results of /bin")
print(bin_result)

not_exist_result = get_file_content("calculator", "pkg/does_not_exist.py")
print("Printing results of not exist")
print(not_exist_result)
