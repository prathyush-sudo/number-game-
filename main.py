# This is a simple number guessing game where the user has to guess a randomly generated number between 1 and 9.
import random
number = random.randint(1,9)
print("Welcome to the Number Guessing Game!")
print("guess the randomized number between 1 to 9")
playing = True
while playing:
    guess = int(input("Enter your guess: "))
    if guess == number:
        print("Congratulations! You guessed the correct number.")
        break
    else:
        print("Sorry, that's not the correct number. Try again!")

    
