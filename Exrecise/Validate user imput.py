Username = input("Write your username: ")

if len(Username) > 12:
    print("Usename can't be more than 12 characters")
    
elif not Username.find(" ") == -1:
    print("Username can't contain spaces")


elif not Username.isalpha():
    print("Username may only contain letters")

else:
    print(f"Hello {Username}")