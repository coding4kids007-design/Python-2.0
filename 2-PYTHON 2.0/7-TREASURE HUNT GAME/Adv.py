import random

def initialize_grid():
    """Create a 5x5 grid filled with '-'."""
    return [['-' for _ in range(5)] for _ in range(5)]

def place_treasure():
    """Randomly choose treasure's row and column."""
    return random.randint(0, 4), random.randint(0, 4)

def give_hint(treasure_row, treasure_col, guess_row, guess_col):
    """Provide a directional hint based on the player's guess."""
    if guess_row < treasure_row:
        return "Move down"
    elif guess_row > treasure_row:
        return "Move up"
    elif guess_col < treasure_col:
        return "Move right"
    elif guess_col > treasure_col:
        return "Move left"
    return "Congratulations! You found the treasure!"

def treasure_hunt():
    """Main function to run the Treasure Hunt game."""
    grid = initialize_grid()
    treasure_row, treasure_col = place_treasure()
    
    print("Welcome to the Treasure Hunt Game!")
    attempts = 0

    while True:
        # Display the current state of the grid
        print("\nCurrent Grid:")
        for row in grid:
            print(" ".join(row))

        # Get the player's guess
        try:
            guess_row = int(input("Enter the row number (0-4): "))
            guess_col = int(input("Enter the column number (0-4): "))
        except ValueError:
            print("Invalid input. Please enter numbers between 0 and 4.")
            continue

        # Ensure the guess is within bounds
        if guess_row not in range(5) or guess_col not in range(5):
            print("Invalid input. Please choose a row and column between 0 and 4.")
            continue

        # Check if the guessed cell is already marked
        if grid[guess_row][guess_col] == 'X':
            print("You already guessed this location! Try a different spot.")
            continue

        # Increment the attempt counter
        attempts += 1

        # Check if the guess is correct
        if guess_row == treasure_row and guess_col == treasure_col:
            print("Congratulations! You found the treasure in {} attempts.".format(attempts))
            break
        else:
            # Mark the guessed cell with 'X' and give a hint
            grid[guess_row][guess_col] = 'X'
            hint = give_hint(treasure_row, treasure_col, guess_row, guess_col)
            print("Hint: {}".format(hint))

# Run the Treasure Hunt Game
treasure_hunt()
