
import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > number:
        print("Too High! Try again.")
    elif guess < number:
        print("Too Low! Try again.")
    else:
        print("Congratulations! You Won!")
        print("Attempts:", attempts)
        break
