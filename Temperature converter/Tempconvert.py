unit = input("Whats your unit (C/F)?: ").upper()
number = float(input("Write your temperature: "))


if unit == "C":
    print(f"{number}°C is {round(number * (9/5) + 32, 1)}°F")


elif unit == "F":
    print(f"{number}°F is {round((number - 32) * (5/9), 1)}°C")

else:
    print(f"Unit {unit} is invalid.")