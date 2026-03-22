#file detection

import os


file_path = "D:\\mini_apps\\Exrecise\\File handle\\test.txt"


if os.path.exists(file_path):
    print(f"The location {file_path} exists!")


    if os.path.isfile(file_path):
        print("That is a file!")

    if os.path.isdir(file_path):
        print("This is a directory")
else:
    print("It doesn't exist")