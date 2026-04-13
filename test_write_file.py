from functions.write_file import write_file

current_result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print("Result for current directory: ")
print(current_result)

pkg_result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print("Result for pkg directory")
print(pkg_result)

tmp_result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print("Results for /bin directory")
print(tmp_result)
