# 23rd NOVEMBER 2026 (2)
#MINI BANKING MANAGEMENT SYSTEM
class account:
    def __init__(self,holder,number,balance):
        self.holder = holder 
        self.number = number
        self.balance = balance
        self.history = [f"Initial Deposit: +{balance}"]

    def deposit(self,amount):
        self.balance += amount
        self.history.append(f"Deposit: +{amount}")
        print("Deposit Successful!")
        print(f"Current Balance: Rs.{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance")
        else:
            self.balance -= amount
            self.history.append(f"Withdraw: -{amount}")
            print("Withdraw Successful!")
            print(f"Current Balance: Rs.{self.balance}")

    def check_balance(self):
        print(f"Current Balance: Rs.{self.balance}")

    def transaction_history(self):
        print("=====    TRANSACTION HISTORY   =====")
        for i in range (len(self.history)):
            print(f"{i+1}. {self.history[i]}")
        print(f"Available Balance: Rs.{self.balance}")


print("====  Create Account  ====")
name = input("Name: ")
initial_deposit = int(input("Initial Deposit: "))
print()

acc = account(name, 1001, initial_deposit)

print("====  ACCOUNT CREATED  ====")
print(f"Account Holder : {acc.holder}")
print(f"Account Number : {acc.number}")
print(f"Balance : Rs.{acc.balance}")
print()

print("MENU:")
print("1. Deposit")
print("2. Withdraw")
print("3. Check Balance")
print("4. Transaction History")
print("5.EXIT")
print()
while True:
    choice = input("Enter Choice:")
    print()

    if choice == "1":
        amount = int(input("Enter Deposit Amount: "))
        acc.deposit(amount)
        print()

    elif choice == "2":
        amount = int(input("Enter Withdrawal Amount: "))
        acc.withdraw(amount)
        print()

    elif choice == "3":
        acc.check_balance()
        print()

    elif choice == "4":
        acc.transaction_history()
        print()

    elif choice == "5":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice! please select 1-5.")
        print()



