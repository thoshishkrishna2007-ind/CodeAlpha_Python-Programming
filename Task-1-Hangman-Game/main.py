
"""
=========================================================
            CODEALPHA PYTHON PROGRAMMING INTERNSHIP
                    TASK 1 - HANGMAN GAME
=========================================================

Developed By : VENKAT THOSHISH KRISHNA
Language     : Python 3
Task         : Hangman Game

Description:
-------------
This is a simple console-based Hangman Game where the
player guesses a hidden word one letter at a time.

Features:
---------
✔ 5 predefined words
✔ Maximum 6 wrong guesses
✔ Tracks guessed letters
✔ Displays current word progress
✔ Input validation
✔ Beginner-friendly code

Concepts Used:
--------------
- random module
- while loop
- if-else statements
- strings
- lists
- functions

=========================================================
"""

import random

# -------------------------------------------------------
# List of predefined words
# -------------------------------------------------------

WORDS = [
    "python",
    "computer",
    "developer",
    "program",
    "keyboard"
]

# -------------------------------------------------------
# Function to display Hangman stages
# -------------------------------------------------------

def display_hangman(wrong):
    stages = [
        """
           +---+
           |   |
               |
               |
               |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """
    ]

    print(stages[wrong])


# -------------------------------------------------------
# Main Game Function
# -------------------------------------------------------

def hangman():

    word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("=" * 55)
    print("          🎮 WELCOME TO HANGMAN GAME 🎮")
    print("=" * 55)
    print("\nGuess the hidden word!")
    print(f"You have {max_wrong} incorrect guesses.\n")

    while wrong_guesses < max_wrong:

        display_hangman(wrong_guesses)

        # Display hidden word
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord :", display_word)

        # Win Condition
        if "_" not in display_word:
            print("\n🎉 Congratulations!")
            print(f"You guessed the word '{word}' correctly!")
            return

        print("\nGuessed Letters :", " ".join(guessed_letters))

        guess = input("\nEnter a letter: ").lower()

        # Input Validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only ONE alphabet.")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct Guess!")
        else:
            print("❌ Wrong Guess!")
            wrong_guesses += 1
            print(f"Remaining Chances : {max_wrong - wrong_guesses}")

    # Game Over
    display_hangman(wrong_guesses)

    print("\n💀 GAME OVER!")
    print(f"The correct word was : {word}")


# -------------------------------------------------------
# Program Entry Point
# -------------------------------------------------------

if __name__ == "__main__":
    hangman()