file_path = "D:/mini_apps/output.txt"

try: 
    with open(file_path, "r") as file:
        content = file.read()

        print(content)


except FileNotFoundError:
    print("File not found!")


except PermissionError:
    print("You do not have premission to read that file!")