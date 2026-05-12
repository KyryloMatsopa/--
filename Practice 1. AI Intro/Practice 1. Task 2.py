import random


# -----------------------------
# 1. Select random word
# -----------------------------
def select_random_word():
    word_list = [
        "apple", "banana", "cherry", "dog", "elephant",
        "flower", "giraffe", "hamburger", "icecream", "jacket"
    ]
    result = random.choice(word_list)
    return result


# -----------------------------
# 2. Display word state
# -----------------------------
def display_word(word, guessed_letters):
    result = ""

    for letter in word:
        if letter in guessed_letters:
            result += letter + " "
        else:
            result += "_ "

    return result.strip()


# -----------------------------
# 3. Main game
# -----------------------------
def hangman_game():
    word_to_guess = select_random_word()
    guessed_letters = []
    max_attempts = 6
    wrong_attempts = 0

    print("Welcome to Hangman!")
    print("Try to guess the word. You can make up to 6 wrong guesses.\n")

    while wrong_attempts < max_attempts:

        print("Word:", display_word(word_to_guess, guessed_letters))
        print("Guessed letters:", guessed_letters)

        guess = input("Enter a letter: ").lower()

        # validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter!\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!\n")
            continue

        guessed_letters.append(guess)

        if guess in word_to_guess:
            print("Correct guess!\n")
        else:
            wrong_attempts += 1
            print(f"Wrong guess! Attempts left: {max_attempts - wrong_attempts}\n")

        # win condition
        if all(letter in guessed_letters for letter in word_to_guess):
            print("\n🎉 YOU WON!")
            print("The word was:", word_to_guess)
            return

    print("\n💀 YOU LOST!")
    print("The word was:", word_to_guess)


# -----------------------------
# Run game
# -----------------------------
hangman_game()