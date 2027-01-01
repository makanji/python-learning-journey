"""Shared Rock, Paper, Scissors rules, using only standard Python."""
import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]
game_names = ["Rock", "Paper", "Scissors"]


def get_computer_choice():
    return random.randint(0, 2)


def get_result(user_choice, computer_choice):
    """Compare two valid move indexes: 0 = Rock, 1 = Paper, 2 = Scissors."""
    if user_choice not in [0, 1, 2] or computer_choice not in [0, 1, 2]:
        raise ValueError("Both choices must be 0, 1 or 2.")

    if computer_choice == user_choice:
        return "Draw!"
    elif computer_choice == 0 and user_choice == 2:
        return "You lose!"
    elif computer_choice == 1 and user_choice == 0:
        return "You lose!"
    elif computer_choice == 2 and user_choice == 1:
        return "You lose!"
    else:
        return "You win!"
