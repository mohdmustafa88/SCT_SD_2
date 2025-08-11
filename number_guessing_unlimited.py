# NUMBER GUESSING GAME - UNLIMITED ATTEMPTS
# This version allows unlimited guesses until correct

import random

secret_number = random.randint(1, 100)

print("Guess the number between 1 and 100!")

while True:
    guess = int(input("Enter your guess: "))
    
    if guess == secret_number:
        print("You got it!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")