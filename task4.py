import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

print("Welcome to Rock-Paper-Scissors Game")

while True:
    user = input("Enter rock, paper, or scissors: ").lower()

    if user not in choices:
        print("Invalid choice! Try again.")
        continue
    computer = random.choice(choices)

    print("You chose:", user)
    print("Computer chose:", computer)
    if user == computer:
        print("It's a Tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print("You Win!")
        user_score += 1
    else:
        print("Computer Wins!")
        computer_score += 1

    print("Score -> You:", user_score, "| Computer:", computer_score)

    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break