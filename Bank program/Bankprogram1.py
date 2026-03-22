money = 0

print("Welcome to the banking program!(1)")

while True:
    action= input ("What do you wanna do? (add,take)(q to exit): ")
    if action == "add":
            while True:
                 
                add = int(input("Enter an ammount you want to add(q to exit): "))
                if add > 0:   
                        money += add
                        break

                else:
                      print("Invalid input")
                
            
    elif action == "take":
            while True:

                take = float(input("How much money do you want to take: "))
                if take > 0:   
                        money -= take
                        break

                else:
                      print("Invalid input")
                      

    elif action == "q":
            print(f"Current balance is {money}")
            break
          



    print(f"Current balance is {money}")