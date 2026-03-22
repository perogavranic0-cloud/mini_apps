number1 = float(input("Write your number(1.): "))
number2 = float(input("Write your number(2.): "))
operator = input("Choose an anction (+,-,*,/)")

if operator == "+":
    print(round(number1+number2,3))

elif operator == "-":
    print(round(number1-number2,3))

elif operator == "*":
    print(round(number1*number2,3))

elif operator == "/":
    print(round(number1/number2,3))

else:
    print(f"{operator} is not a valid operator")