
import random

words = ["python", "apple", "school", "coding", "computer"]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 7

print("Welcome to Hangman Game!")

while wrong_guesses < max_attempts and not all(letter in guessed_letters for letter in secret_word):

    print("\nWord: ", end="")

    for letter in secret_word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print("\nIncorrect guesses:", wrong_guesses)

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

if all(letter in guessed_letters for letter in secret_word):
    print("\nCongratulations! You guessed:", secret_word)
else:
    print("\nGame Over! The word was:", secret_word)
