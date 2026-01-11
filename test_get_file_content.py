from functions.get_file_content import get_file_content


lorem_contents = get_file_content("calculator", "lorem.txt")
print(len(lorem_contents))
print(lorem_contents[-100:])

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))