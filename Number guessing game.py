#number guesiing game program from 1 to 10

from random import randint

secret_number = randint(1, 10)
attempts = 0
print(secret_number)

while True:
            #error handling code from user input if is not an interger
    try:
        guess = int(input("Guess a number from 1 to 10: "))
    except ValueError:
        print("That's not a number. Try again.")


    if guess < 1 or guess > 10:
        print("Out of range! Try again.")
        continue                # skip counting this guess

    attempts += 1

    if guess == secret_number:
        print(f"Congratulations! You guessed it in {attempts} tries.")
        break                   # exit the loop
    elif guess < secret_number:
        print("It's too low, try a higher number.")
    else:
        print("It's too high, try a lower number.")