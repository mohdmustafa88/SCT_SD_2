# NUMBER GUESSING GAME - 7 ATTEMPTS
# This version limits the user to 7 attempts

import random

secret_number = random.randint(1, 100)
attempts = 0

print("Guess the number between 1 and 100!")
print("You have 7 attempts!")

while attempts < 7:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1
    
    if guess == secret_number:
        print("You got it!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

if attempts == 7 and guess != secret_number:
    print("Game over! The number was", secret_number)