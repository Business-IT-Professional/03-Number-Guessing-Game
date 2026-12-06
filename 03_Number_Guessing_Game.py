#GUESSING THE NUMBER PYTHON PROGRAM

import random

print("Note! Guess the Number in Between 0 to 20")
user_guess = int(input("Guess the Number:"))
num_guess = random.randrange(0,20)
var = 0
if user_guess == num_guess:
            print("Hi! you guessed it right, nice")
else:
    print("<Only 5 attempts allowed!>")
while user_guess!=num_guess:
        user_guess = int(input("Oh! guess it again:"))
        var = var+1
        if user_guess == num_guess:
            print("Hi! you guessed it right, nice")
        if var ==5:
            break

