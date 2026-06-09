# Hangman Game

## Overview

This is a simple console-based Hangman Game developed in Python. The player tries to guess a randomly selected word one letter at a time. The game ends when the player successfully guesses the word or reaches the maximum number of incorrect guesses.

## Features

* Random word selection from a predefined list
* Letter-by-letter guessing
* Input validation for user guesses
* Maximum of 6 incorrect attempts
* Win and lose conditions
* Simple console-based interface

## Technologies Used

* Python
* Random Module

## Concepts Used

* Variables
* Lists
* Strings
* Conditional Statements (if-else)
* Loops (while, for)
* Functions from the random module
* User Input Handling

## How to Run the Project

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project folder:

   ```bash
   cd Hangman-Game
   ```

3. Run the program:

   ```bash
   py hangman.py
   ```

## Sample Gameplay

```text
Welcome to Hangman!

Word: _ _ _ _ _
Guesses Left: 6

Enter a letter: a
Correct Guess!

Word: a _ _ _ _

Enter a letter: p
Correct Guess!

Word: a p p _ _

Enter a letter: l
Correct Guess!

Word: a p p l _

Enter a letter: e
Correct Guess!

Congratulations! You Won!
The word was: apple
```

## Project Structure

```text
Hangman-Game/
│
├── hangman.py
└── README.md
```

## Future Enhancements

* Add difficulty levels
* Allow players to guess the complete word
* Display previously guessed letters
* Add score tracking
* Create a graphical user interface (GUI)

## Author

Lakshmi Mounika Samudrala
