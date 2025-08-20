import random

def display_hangman(wrong_guesses):
    """
    Display hangman figure based on number of wrong guesses.
    """
    stages = [
        """
           --------
           |      |
           |      
           |    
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
           |     /|
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |     /
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |     / \\
           |     
           -
        """
    ]
    print(stages[wrong_guesses])

def display_word(word, guessed_letters):
    """
    Display the word with guessed letters revealed and others as underscores.
    """
    display = ""
    for letter in word:
        if letter.lower() in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman():
    """
    Main hangman game function.
    """
    # List of predefined words
    words = ["python", "computer", "hangman", "programming", "challenge"]
    
    # Randomly select a word
    word = random.choice(words).upper()
    
    # Game state variables
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6
    
    print("🎮 Welcome to Hangman!")
    print("Guess the word one letter at a time.")
    print(f"You have {max_wrong_guesses} wrong guesses allowed.\n")
    
    # Main game loop
    while wrong_guesses < max_wrong_guesses:
        # Display current game state
        print(f"Word: {display_word(word, guessed_letters)}")
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong_guesses}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        display_hangman(wrong_guesses)
        
        # Check if player has won
        if all(letter.lower() in guessed_letters for letter in word):
            print("🎉 Congratulations! You guessed the word!")
            print(f"The word was: {word}")
            return
        
        # Get player's guess
        while True:
            guess = input("Enter a letter: ").lower().strip()
            
            # Validate input
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue
            
            if guess in guessed_letters:
                print("You already guessed that letter!")
                continue
            
            break
        
        # Add guess to guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word.lower():
            print(f"✓ Good guess! '{guess.upper()}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"✗ Sorry, '{guess.upper()}' is not in the word.\n")
    
    # Game over - player lost
    display_hangman(wrong_guesses)
    print("💀 Game Over! You ran out of guesses.")
    print(f"The word was: {word}")

def main():
    """
    Main function to run the game with option to play again.
    """
    while True:
        play_hangman()
        
        # Ask if player wants to play again
        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
            if play_again in ['yes', 'y']:
                print("\n" + "="*50 + "\n")
                break
            elif play_again in ['no', 'n']:
                print("Thanks for playing Hangman!")
                return
            else:
                print("Please enter 'yes' or 'no'.")

# Run the game if this script is executed directly
if __name__ == "__main__":
    main()