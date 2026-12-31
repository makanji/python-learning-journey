"""Play in a normal Python terminal using the shared game rules."""
from game import evaluate_choice

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

stage = "route"

while stage not in ("won", "lost"):
    if stage == "route":
        choice = input("Choose Beach or Forest: ")
    elif stage == "crossing":
        choice = input("Choose Bridge or Climb: ")
    else:
        choice = input("Choose Gold, Silver or Bronze: ")

    stage, message = evaluate_choice(stage, choice)
    print(message)

if stage == "won":
    print("You win!")
else:
    print("Game over.")
