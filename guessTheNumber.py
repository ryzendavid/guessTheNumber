#guess the number is a python game that let's user choose a number between 1 and 10... 

import random

print("Welcome to guess the number, Please pick a number from 1 - 32")

def guessNumberFunc():
    secret_number = random.randint(1,10)
    attempts = 0

    print("Welcome to guess the number, Please pick a number from 1 - 10")

    while True: 
        attempts += 1
        user_input = input(f"Attempt {attempts}: Enter your guess")
        if not user_input.isdigit():
            print("Invalid number. Please enter a whole number")
            continue

        guess = int(user_input)
        if guess < 1 or guess > 10:
         print("Please enter a number between 1 - 10")
         continue

        if guess < secret_number:
            print("Wrong number sorry, Try higher")
        
        elif guess > secret_number:
            print("Wrong Number, Too high")
        
        else:
         print("Correct welldone. That is the correct Number 🎉")

        break
    if __name__ == "_main_":
         guessNumberFunc()


guessNumberFunc()
