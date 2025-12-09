from functions.get_file_content import get_file_content

test1 = get_file_content("calculator", "lorem.txt")
print(f'{test1}\nLength: {len(test1)}')

test2 = get_file_content("calculator", "main.py")
print(f'{test2}\nLength: {len(test2)}')

test3 = get_file_content("calculator", "pkg/calculator.py")
print(f'{test3}\nLength: {len(test3)}')

test4 = get_file_content("calculator", "/bin/cat")
print(f'{test4}\nLength: {len(test4)}')

test5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f'{test5}\nLength: {len(test5)}')
