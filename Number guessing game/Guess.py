import random

number = random.randint (1,100)
guess = number

counter = 0

while True:
    x = int(input("Write a number from 1-100: "))
    counter += 1
    if x == guess:
        break
        
    if x > guess:
        print("Too high!")

    elif x < guess:
        print("Too low!")

print(f"Well done! The number was {guess}")
print(f"Number of guesses: {counter}")

