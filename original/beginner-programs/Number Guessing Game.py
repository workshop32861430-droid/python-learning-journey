#NUMBER GUESSING GAME
import random
lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print("Welcome to the Number Guessing Game!")
print(f"I'm thinking of a number between {lowest_num} and {highest_num}. Can you guess what it is?")

while is_running:
    guess = input("Enter your guess:")

    if not guess.isdigit():
        print("please enter a valid number.")
        continue
    else:
            guess = int(guess)
            guesses += 1

    if int(guess) < lowest_num or int(guess) > highest_num:
        print(f"it is out of range, please enter a number between {lowest_num} and {highest_num}.")
        continue
    elif int(guess) < answer:
        print("Too low! Try again.")
    elif int(guess) > answer:
        print("Too high! Try again.")
    else:
         print(f"congratulations! you guesssed the number {answer} in {guesses} guesses.")
         is_running = False


    