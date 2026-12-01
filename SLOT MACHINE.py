#PYHTON BANKING PROGRAM
#SHOW BALANCE, DEPOSIT, WITH DRAW

balance = 0


def show_balance():
    print(f"your balance is {balance:.2f} ruppees")


def deposit():
    amount = float(input("Enter a amount to deposit: "))
    if amount < 0:
        print("That's not a valid amount")
        return 0
    else:
        return amount


def withdraw():
    amount = float(input("Enter amount to be withdrawn: "))
    if amount > balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("Invalid amount")
        return 0
    else:
        return amount


def main():
    is_running = True

    while is_running:
        print("***********BANKING PROGRAM*************")
        print("1.Show Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.EXIT")

        choice = input("Please Enter Your Choice(1-4): ")
        if choice == '1':
            print("-"*50)
            print("______YOUR BALANCE______")
            show_balance()
            print("-"*50)
        elif choice == '2':
            print("-"*50)
            print("______DEPOSIT______")
            balance += deposit()
            print("-"*50)
        elif choice == '3':
            print("-"*50)
            print("______WITHDRAW______")
            balance -= withdraw()
            print("-"*50)
        elif choice == '4':
            is_running = False
        else:
            choice = input("Please Enter Your Choice(1-4): ")

    print("THANK YOU!")


if __name__ == "__main__":
    main()


