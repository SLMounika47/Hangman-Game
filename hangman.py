import random

words = ["python", "apple", "banana", "tiger", "school"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("Welcome to Hangman!")

while incorrect_guesses < max_guesses:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guesses Left:", max_guesses - incorrect_guesses)

    if "_" not in display_word:
        print("Congratulations! You Won!")
        print("The word was:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter.")
        continue

    if guess in guessed_letters:
        print("Already guessed.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        incorrect_guesses += 1
        print("Wrong Guess!")

if incorrect_guesses == max_guesses:
    print("\nGame Over!")
    print("The word was:", word)