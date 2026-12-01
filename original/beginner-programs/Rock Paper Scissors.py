#ROCK PAPER SCISSORS GAME
import random
options = ["rock", "paper", "scissors"]
player = 0
computer = random.choice(options)
is_running = True

player = input("Enter your choice (rock, paper, scissors): ").lower()
print(f"player : {player}")
print(f"computer : {computer}")
while is_running:
    if player not in options:
        player = input("Invalid input! Please choose rock, paper, or scissors: ").lower()
    else:
        if player == computer:
            print("It's a tie!")
        elif player == "rock" and computer == "scissors":
            print("You win!") 
        
        elif player == "paper" and computer == "rock":
            print("You win!")
        elif player == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("Computer wins!")
        is_running = False
