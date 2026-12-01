#Slot Machine
import random
def spin_row():
    symbols = ['🍒','🍉' ,'🍋' ,'🔔' ,'⭐']
    results = [random.choice(symbols) for symbol in range(3)]   # _ = place holder
    #for symbol in range(3):
     #   results.append(random.choice(symbols))
    return results
def print_row(row):
    print("-"*13)
    print(" | ".join(row))# Using the join method we are going to take our iterable in this case our list each element is joined by a space
    print("-"*13)
def get_payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet*3
        elif row[0] == '🍉':
            return bet*4
        elif row[0] == '🍋':
            return bet*5
        elif row[0] == '🔔':
            return bet*6
        elif row[0] == '⭐':
            return bet*7
    return 0
        
    
def main():
    balance = 5000

    while balance > 0:
        print("_"*27)
        print("Welcome to the Python Slots")
        print("symbols: 🍒  🍉 🍋 🔔 ⭐")
        print(f"Current Balance: {balance} ruppees")
        print("_"*27)
        bet = input("Enter the amount that you want to bet: ")

        if not bet.isdigit():
            print("Please enter a valid number")
            continue
        bet = int(bet)
        if bet > balance:
            print("Insuffucient funds")
            continue
        if bet <= 0:
            print("invalid amount")
            continue
        balance -= bet
        row = spin_row()
        print("Spinning.....\n")
        print_row(row)
        payout = get_payout(row, bet)
        if payout > 0:
            print(f"you won {payout} ruppees")
        else:
            print("Try again")

        balance += payout
        play_again = input("Do you want to spin again? (Y/N): ").upper()
        if play_again != 'Y':
            break

    print(f"Game over! your final balance is {balance} ruppees ")
         
    

if __name__ == '__main__':
    main()