# Snake Water Gun Game

import random

print("SNAKE WATER GUN GAME")

# Choices list
game_list = ["snake", "water", "gun"]

while True:

    # User input
    user = input("\nEnter Snake, Water or Gun: ").lower()

    # Computer choice
    computer = random.choice(game_list)

    print("Computer Chose:", computer)

    # Match draw
    if user == computer:
        print("😐 Match Draw")

    # User wins conditions
    elif (
        (user == "snake" and computer == "water") or
        (user == "water" and computer == "gun") or
        (user == "gun" and computer == "snake")
    ):
        print("🎉 You Win")

    # Computer wins
    elif user in game_list:
        print("💻 Computer Wins")

    # Invalid input
    else:
        print("❌ Invalid Input")

    # Play again option
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\n👋 Game Over")
        break
