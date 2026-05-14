"""
(c) Murat Kaygusuz, MD, FAAP
Pediatrician

Number Guessing Game - Computer Guesses Your Number

The computer will try to guess your random number between 0 and 99
by using binary search based on your feedback (bigger, smaller, correct).
"""

def play_number_guesser():
    """
    Main game loop where the computer guesses the user's number.
    Uses binary search algorithm for efficient guessing.
    """
    print("=" * 50)
    print("NUMBER GUESSING GAME")
    print("=" * 50)
    print("\nThink of a number between 0 and 99.")
    print("I'll try to guess it!")
    print("\nWhen I make a guess, respond with:")
    print("  'bigger'  - if your number is bigger than my guess")
    print("  'smaller' - if your number is smaller than my guess")
    print("  'correct' - if I guessed it right!")
    print("=" * 50)
    
    low = 0
    high = 99
    attempts = 0
    
    while True:
        # Calculate the middle value (binary search)
        guess = (low + high) // 2
        attempts += 1
        
        print(f"\nAttempt {attempts}: Is your number {guess}?")
        
        # Get user feedback
        while True:
            response = input("Your answer (bigger/smaller/correct): ").strip().lower()
            if response in ['bigger', 'smaller', 'correct']:
                break
            else:
                print("Invalid input. Please enter 'bigger', 'smaller', or 'correct'.")
        
        if response == 'correct':
            print(f"\n🎉 Success! I guessed your number {guess} in {attempts} attempts!")
            print("=" * 50)
            break
        elif response == 'bigger':
            # Your number is bigger, so adjust the lower bound
            low = guess + 1
            print(f"   -> Your number is bigger than {guess}")
        elif response == 'smaller':
            # Your number is smaller, so adjust the upper bound
            high = guess - 1
            print(f"   -> Your number is smaller than {guess}")
        
        # Check if the search space is valid
        if low > high:
            print("\n❌ Something went wrong. Please make sure you're thinking of a valid number!")
            print("=" * 50)
            break


def main():
    """Entry point for the program."""
    while True:
        play_number_guesser()
        
        # Ask if the user wants to play again
        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
            if play_again in ['yes', 'y', 'no', 'n']:
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
        
        if play_again in ['no', 'n']:
            print("\nThanks for playing! Goodbye! 👋")
            break
        print("\n")


if __name__ == "__main__":
    main()
