#Concession Stand Program

menu = {
    "pizza": 100,
    "chicken biryani": 250,
    "popcorn": 80,
    "chicken lolipop": 250,
    "french fries": 150,
    "chips": 50,
    "fried chicken": 250,
    "soda": 60,
    "soft drink": 40}

cart = []
total = 0
print("-----------------------------------------------")
print("Welcome to the Concession Stand!")
print("Here is our menu:")
for key, value in menu.items():
    print(f"{key:20}: {value:.2f} ruppes")
print("-----------------------------------------------")

while True:
    food = input("What would you like to order? (Type 'done' when finished): ").lower()
    if food == "done":
        print("your cart:", cart)
        print(f"Your total is: {total:.2f} ruppes")
        break
    
    elif food in menu:
        cart.append(food)
        total += menu[food]
        
    else:
        print("Sorry, we don't have that item. Please choose from the menu.")