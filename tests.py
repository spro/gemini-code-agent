from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def test_get_files_info(working_directory, directory="."):
    if directory == ".":
        directory_name = "current directory"
    else:
        directory_name = f"'{directory} directory"

    info = get_files_info(working_directory, directory)
    if info.startswith("Error:"):
        info = "    " + info
    print(f"Result for {directory_name}:\n" + info)
    print()


# test_get_files_info("calculator", ".")
# test_get_files_info("calculator", "pkg")
# test_get_files_info("calculator", "/bin")
# test_get_files_info("calculator", "../")


def test_get_file_content(working_directory, filename):
    print(get_file_content(working_directory, filename))
    print()


# test_get_file_content("calculator", "main.py")
# test_get_file_content("calculator", "pkg/calculator.py")
# test_get_file_content("calculator", "/bin/cat")
# test_get_file_content("calculator", "pkg/does_not_exist.py")


def test_write_file(working_directory, filename, content):
    print(write_file(working_directory, filename, content))
    print()


# test_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
# test_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
# test_write_file("calculator", "/tmp/temp.txt", "this should not be allowed")


def test_run_python_file(working_directory, file_path, args=[]):
    print(run_python_file(working_directory, file_path, args))
    print()


test_run_python_file("calculator", "main.py")
test_run_python_file("calculator", "main.py", ["3 + 5"])
test_run_python_file("calculator", "tests.py")
test_run_python_file("calculator", "../main.py")
test_run_python_file("calculator", "nonexistent.py")
