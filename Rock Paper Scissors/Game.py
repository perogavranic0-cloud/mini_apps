import random
import time
options = ("rock", "paper", "scissors")
print(options)
player = None
computer = random.choice(options)

while player not in options:
    player = input("Choose (Rock, Paper or Scissors): ").lower()
print(f"Player:{player}")
print(f"Computer: {computer}")


if player == computer:
    print("It's a tie!")

elif player == "rock" and computer == "scissors":
    print("You win!")

elif player == "paper" and computer == "rock":
    print("You win!")

elif player == "scissors" and computer == "paper":
    print("You win!")

else:
    print("You lose!")