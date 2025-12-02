import random
import os

def score():
            print (110-i*10)
def clear():
      os.system('cls' if os.name == 'nt'else 'clear')

guess = 0
PlayAgain = True

while (PlayAgain == True):
        clear()
        x = random.randint(1,50)
        guess = 0
        i = 0
        print("Guess a secret number between 1 and 50")

        while (guess != x):
                guess = int(input("Enter your guess: "))
                if guess > x:
                    clear()
                    print("Guess lower")
                elif guess < x:
                    clear()
                    print("Guess higher")
                i = i + 1
        print("That's right, you guessed it!")
        print("\nYour score = ")
        score()
        print("\n")

        scooby = input("Would you like to play again? (yes or no)")
        if scooby == 'yes':
            PlayAgain = True
        else:
            PlayAgain = False
 
