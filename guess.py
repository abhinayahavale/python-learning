import random
secret_number = random.randint(1,100)
attempts = 0
print("welcome to the number guessing game!")
print("guess a number between 1 and 100.")
while True:
    try:
        guess = int(input("enter your guess: "))
        attempts += 1
        if guess > secret_number:
            print("too high! Try again.")
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("congratulations! you guessed it correctly!")
            print("number of attempts:", attempts)
            break
    except ValueError:
        print("Invalid input! Please enter a numeric value.")
        continue



