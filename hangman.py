import random

words = ["apple", "python", "banana", "computer", "school"]
word = random.choice(words)
lives = 6
guessed = []

print("Welcome to Hangman!")

while lives > 0:
    display = []

    for letter in word:
        if letter in guessed:
            display.append(letter)
        else:
            display.append("_")

    print("\nWord:", " ".join(display))
    print("Lives remaining:", lives)
    print("Guessed letters:", guessed)

    if "_" not in display:
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
        continue

    if guess in guessed:
        print("You already guessed that letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        lives -= 1
        print("Wrong guess! You lost a life.")

if lives == 0:
    print("\nGame over!")
    print("The word was:", word)
