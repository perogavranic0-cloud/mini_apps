Rows = int(input("Enter the number of rows:"))
Columns = int(input("Enter the number of columns: "))
Symbol = input("Enter the number of symbols: ")

for i in range(Rows):
    for x in range(Columns):
        print(Symbol , end="")
    print()