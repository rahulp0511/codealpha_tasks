import random

def hangman():
    # Predefined list of words
    words = ["python", "game", "chatbot", "simple", "random"]
    word = random.choice(words)  # Select a random word
    guessed = ["_"] * len(word)  # Display underscores for letters
    attempts = 6                 # Allowed wrong guesses
    guessed_letters = []         # Track letters already guessed

    print("Welcome to Hangman!")
    print("You have 6 chances to guess the word.")
    print("Word:", " ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("Guess a letter: ").lower()

        # Check for invalid input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
            # Reveal the guessed letter(s) in the word
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        print("Word:", " ".join(guessed))

    # Game outcome
    if "_" not in guessed:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

# Run the game
hangman()
