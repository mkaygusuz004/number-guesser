# Number Guesser Game 🎯

A Python program where the computer tries to guess your random number between 0 and 99 using an efficient binary search algorithm.

## How to Play

1. **Run the program:**
   ```bash
   python number_guesser.py
   ```

2. **Think of a number** between 0 and 99 (don't tell the computer!)

3. **Respond to each guess** with one of:
   - `bigger` - if your number is bigger than the guess
   - `smaller` - if your number is smaller than the guess
   - `correct` - if the computer guessed it right!

4. **Watch the computer find your number** in just 6-7 attempts on average!

## Features

✨ **Binary Search Algorithm** - Efficiently finds any number between 0-99 in maximum 7 guesses
💬 **Interactive Gameplay** - Simple and intuitive feedback system
🎮 **Multiple Rounds** - Play as many times as you want
✅ **Input Validation** - Ensures you provide valid responses
📊 **Attempt Tracking** - Displays how many attempts it took

## Example Gameplay

```
==================================================
NUMBER GUESSING GAME
==================================================

Think of a number between 0 and 99.
I'll try to guess it!

When I make a guess, respond with:
  'bigger'  - if your number is bigger than my guess
  'smaller' - if your number is smaller than my guess
  'correct' - if I guessed it right!
==================================================

Attempt 1: Is your number 49?
Your answer (bigger/smaller/correct): bigger
   -> Your number is bigger than 49

Attempt 2: Is your number 74?
Your answer (bigger/smaller/correct): smaller
   -> Your number is smaller than 74

Attempt 3: Is your number 61?
Your answer (bigger/smaller/correct): bigger
   -> Your number is bigger than 61

Attempt 4: Is your number 67?
Your answer (bigger/smaller/correct): correct

🎉 Success! I guessed your number 67 in 4 attempts!
==================================================

Do you want to play again? (yes/no): no

Thanks for playing! Goodbye! 👋
```

## Requirements

- Python 3.6 or higher

## Installation

Clone the repository:
```bash
git clone https://github.com/mkaygusuz004/number-guesser.git
cd number-guesser
```

## Author

Created by [@mkaygusuz004](https://github.com/mkaygusuz004)

## License

This project is open source and available under the MIT License.
