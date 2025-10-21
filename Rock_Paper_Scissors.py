# 🎮 Rock, Paper, Scissors Game
# Author: You!
# Description: A simple Python game where the user plays Rock, Paper, Scissors against the computer.

import random  # Import random module for computer’s random choice

# Constants representing possible moves
ROCK = 'r'
SCISSORS = 's'
PAPER = 'p'

# Dictionary that maps each move to its corresponding emoji (for fun visuals)
emojis = {"r": "🪨", "s": "✂️", "p": "📃"}

# Convert the emoji dictionary keys into a tuple of possible choices
choices = tuple(emojis.keys())

# Debug print: shows possible moves (optional, can be removed)
print(choices)

# 🧍‍♀️ Function to get the user's choice
def get_user_choice():
    while True:
        # Ask user to choose between r, p, or s
        user_choice = input("Rock, paper, or scissors? (r/p/s): ").lower()

        # If valid input, return it
        if user_choice in choices:
            return user_choice
        else:
            # If invalid, print message and ask again
            print("Invalid choice! Please enter r, p, or s.")

# 🖥️ Function to display both user and computer choices
def display_choices(user_choice, computer_choice):
    print(f"You chose {emojis[user_choice]}")  # Show user's emoji choice
    print(f"Computer chose {emojis[computer_choice]}")  # Show computer's emoji choice

# 🧠 Function to determine the winner
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie!")  # Same choices
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or
        (user_choice == PAPER and computer_choice == ROCK) or
        (user_choice == SCISSORS and computer_choice == PAPER)
    ):
        print("🎉 You win!")  # User’s winning scenarios
    else:
        print("😔 You lose. Computer wins!")  # Computer wins otherwise

# 🔁 Main game loop function
def play_game():
    while True:
        # Get player choice
        user_choice = get_user_choice()

        # Randomly generate computer choice
        computer_choice = random.choice(choices)

        # Display both choices
        display_choices(user_choice, computer_choice)

        # Determine and print who won
        determine_winner(user_choice, computer_choice)

        # Ask if user wants to continue
        should_continue = input("Continue? (y/n): ").lower()
        if should_continue == "n":
            print("Thanks for playing! 👋")
            break  # Exit loop if user says 'no'

# 🏁 Start the game
play_game()
