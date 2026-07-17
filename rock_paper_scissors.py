import random

print("Rock, Paper, Scissors Game")

rock = "rock"
paper = "paper"
scissors = "scissors"

print("Choose rock, paper, or scissors:")
user_choice = input("Your choice: ").lower()

if user_choice not in [rock, paper, scissors]:
    print("Invalid choice. Please choose rock, paper, or scissors.")
else:
    computer_choice = random.choice([rock, paper, scissors])

    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == rock and computer_choice == scissors) or \
         (user_choice == paper and computer_choice == rock) or \
         (user_choice == scissors and computer_choice == paper):
        print("You win!")
    else:
        print("Computer wins!")