menu = {"pizza": 3.00,
        "nachos": 4.50,
        "popcorn": 2.50,
        "fries": 2.50,
        "chips": 1.20,
        "pretzel": 3.50,
        "soda": 2.75,
        "lemonade": 3.25}


cart = []

total = 0

print("-------Menu-------")
for key,value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("------------------")

while True:
    food_buy = input("Select an item (q to quit): ").lower()

    if food_buy == "q":
        break
    elif menu.get(food_buy)is not None:
        cart.append(food_buy)

print("----Your order----") 
for food in cart:
    total += menu.get(food)
    print(food, end=" ")


   

print()
print(f"Total is: ${total:.2f}")


