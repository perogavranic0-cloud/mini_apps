txt_data = "I like pizza"


file_path = "D:\mini_apps\Exrecise\File handle\File write"

with open(file_path, "w" ) as file:
    file.write(txt_data)
    print(f"Done, txt file {file_path}was created")

