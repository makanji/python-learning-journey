"""Console version of the Day 4 project."""
from game import game_images, game_names, get_computer_choice, get_result

print("Welcome to Today's Fun Game!")
print("Choose 0 for Rock, 1 for Paper, or 2 for Scissors.")

user_input = input("Your choice: ").strip()

if user_input in ["0", "1", "2"]:
    user_choice = int(user_input)
    computer_choice = get_computer_choice()

    print(f"You chose {game_names[user_choice]}:")
    print(game_images[user_choice])

    print(f"Computer chose {game_names[computer_choice]}:")
    print(game_images[computer_choice])

    print(get_result(user_choice, computer_choice))
else:
    print("Invalid choice. Please run the game again.")
