import random

# The computer picks a secret number between 1 and 20
secret_number = random.randint(1, 20)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 20.")

while True:
    guess_text = input("Your guess: ")

    # Make sure the player typed a number
    if not guess_text.isdigit():
        print("Please type a whole number.")
        continue

    guess = int(guess_text)
    attempts = attempts + 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("You got it in", attempts, "attempts!")
        break