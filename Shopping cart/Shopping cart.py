foods = []
prices = []
total = 0

while True:
    food = input("Which fruit do you want to buy (q to quit) ?: ")
   
    if food.lower() == "q":
            break

    else:
          price = float(input(f"Enter the price of {food}: "))
          foods.append(food)
          prices.append(price)


print("-----Your Cart-----")

for food in foods:
      print(food)

for price in prices:
      total += price
print("-"*19)
print(f"Your total is {total}")
      