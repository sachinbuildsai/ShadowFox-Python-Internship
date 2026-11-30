 
import random

# Words and their hints
word_hints = {
    "python": "A popular programming language",
    "apple": "A fruit",
    "computer": "An electronic machine",
    "college": "A place where students study",
    "developer": "A person who writes code"
}

# Select a random word
word = random.choice(list(word_hints.keys()))
hint = word_hints[word]

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

hangman_stages = [
    """
     -----
     |   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

print("===== WELCOME TO HANGMAN GAME =====")
print("Guess the hidden word!")
print("Hint:", hint)

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print(hangman_stages[wrong_guesses])
    print("Wrong guesses:", wrong_guesses, "/", max_attempts)

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Enter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

else:
    print(hangman_stages[wrong_guesses])
    print("Game Over! You lost.")
    print("The correct word was:", word)

print("Thanks for playing!")
