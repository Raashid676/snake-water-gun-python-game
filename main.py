import random
import time

# ---------------------------------------
# Snake Water Gun Game - Clean Version
# Author: Raashid
# ---------------------------------------

OPTIONS = ["snake", "water", "gun"]

def decide_winner(user, comp):
    """Determine game winner between user and computer."""
    if user == comp:
        return "draw"

    rules = {
        "snake": "water",  # snake drinks water
        "water": "gun",    # water damages gun
        "gun": "snake"     # gun kills snake
    }

    return "user" if rules[user] == comp else "computer"


def play_round():
    """Play one round of the game."""
    print("\n--- New Round ---")

    user_choice = input("Choose (snake / water / gun): ").strip().lower()

    if user_choice not in OPTIONS:
        print(" Invalid choice. Try again.")
        return None

    comp_choice = random.choice(OPTIONS)

    print("Computer choosing...", end="")
    time.sleep(0.7)
    print(f" {comp_choice}")

    result = decide_winner(user_choice, comp_choice)

    if result == "draw":
        print(" It's a draw.")
    elif result == "user":
        print(" You win!")
    else:
        print(" Computer wins.")

    return result


def game():
    print("====== Snake Water Gun Game ======")
    print("Type 'exit' anytime to quit.")
    
    user_score = 0
    comp_score = 0

    while True:
        user_input = input("\nPress Enter to play round or type 'exit': ").strip().lower()
        if user_input == "exit":
            break

        result = play_round()
        if result == "user":
            user_score += 1
        elif result == "computer":
            comp_score += 1

        print(f"\nScore → You: {user_score} | Computer: {comp_score}")

    print("\n===== Final Result =====")
    if user_score > comp_score:
        print(" You Won the Game!")
    elif user_score < comp_score:
        print(" Computer Won the Game!")
    else:
        print(" The Game Ended in a Draw.")


if __name__ == "__main__":
    game()
