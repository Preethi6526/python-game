import random

# Initialize scores
user_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors Game!")
print("Instructions:")
print("Type rock, paper, or scissors")
print("Type 'exit' to stop the game\n")

while True:
    # User input
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    if user_choice == "exit":
        print("\nThanks for playing!")
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.\n")
        continue

    # Computer choice
    computer_choice = random.choice(["rock", "paper", "scissors"])

    print(f"\nYou choose: {user_choice}")
    print(f"Computer choose: {computer_choice}")

    # Game logic
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print(" You win this round!")
        user_score += 1
    else:
        print(" Computer wins this round!")
        computer_score += 1

    # Display scores
    print(f"\nScore → You: {user_score} | Computer: {computer_score}")

    # Play again option
    play_again = input("\nDo you want to play another round? (yes/no): ").lower()
    if play_again != "yes":
        print("\nFinal Score:")
        print(f"You: {user_score} | Computer: {computer_score}")
        print(" Game Over. Thanks for playing!")
        break

    print("\n-----------------------------------\n")
