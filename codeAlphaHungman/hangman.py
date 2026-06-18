import random

def display_hangman(tries):
    """Display the hangman stages"""
    stages = [
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |    
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|
           |    
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |    
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |    
           |    
           |     
           -
        """
    ]
    return stages[tries]


def get_word():
    """Select a random word from the predefined list"""
    words = ["python", "hangman", "computer", "programming", "algorithm"]
    return random.choice(words).upper()


def play_hangman():
    """Main game loop"""
    word = get_word()
    word_length = len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6

    # Welcome message
    print("Welcome to Hangman!")
    print(f"The word has {word_length} letters.")
    print(display_hangman(tries))

    # Main game loop
    while not guessed and tries > 0:
        # Display current progress
        guess = input("\nGuess a letter or the whole word: ").upper()

        # Validate input
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print(f"You already guessed the letter '{guess}'.")
            elif guess not in word:
                print(f"'{guess}' is not in the word.")
                guessed_letters.append(guess)
                tries -= 1
            else:
                print(f"Great! '{guess}' is in the word!")
                guessed_letters.append(guess)

        elif len(guess) == word_length and guess.isalpha():
            if guess in guessed_words:
                print(f"You already guessed the word '{guess}'.")
            elif guess != word:
                print(f"The word '{guess}' is not correct.")
                guessed_words.append(guess)
                tries -= 1
            else:
                guessed = True
                word = guess

        else:
            print("Invalid input. Please enter a letter or guess the whole word.")

        # Display current state of word
        word_display = ""
        for letter in word:
            if letter in guessed_letters:
                word_display += letter + " "
            else:
                word_display += "_ "

        print(f"Word: {word_display}")
        print(f"Incorrect guesses remaining: {tries}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(display_hangman(tries))

    # Game over conditions
    if guessed:
        print(f"\n🎉 Congratulations! You guessed the word '{word}' correctly!")
    else:
        print(f"\n😢 Game Over! The word was '{word}'.")


# Run the game
if __name__ == "__main__":
    play_hangman()

    # Ask to play again
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again in ["yes", "y"]:
            print("\n" * 2)
            play_hangman()
        elif play_again in ["no", "n"]:
            print("Thanks for playing Hangman! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'.")
