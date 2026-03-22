unit = input("Enter your unit (kg/lb): ").lower()
number = float(input("Write your number: "))

if unit == "kg":
    print(f"{number}kg is {round(number * 2.20462, 2)} lb")

elif unit == "lb":
    print(f"{number}lb is {round(number * 0.45359237, 3)} kg")

else:
    print("Invalid unit")