"""Treasure Island game rules — no Streamlit required."""


def evaluate_choice(stage, choice):
    """Return the next stage and a message for the player's choice."""
    choice = choice.strip().lower()

    if stage == "route":
        if choice == "forest":
            return "crossing", "You're on the right path!"
        elif choice == "beach":
            return "lost", "You were lost in the storm."

    elif stage == "crossing":
        if choice == "bridge":
            return "chest", "You crossed the ravine safely!"
        elif choice == "climb":
            return "lost", "You fell into the ravine."

    elif stage == "chest":
        if choice == "gold":
            return "won", "You found the treasure!"
        elif choice == "silver":
            return "lost", "The chest is empty!"
        elif choice == "bronze":
            return "lost", "You triggered a trap!"

    return stage, "Invalid choice. Please try again."
