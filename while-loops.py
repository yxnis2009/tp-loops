number = 7
guess = int(input("Guess the number: "))

while True:
    if guess > 7:
        print("Too high! Try again.")
        guess = int(input("Guess the number: "))    
    elif guess < 7:
        print("Too low! Try again.")
        guess = int(input("Guess the number: "))
    else:
        print("Congratulations! You've guessed it.")
        break