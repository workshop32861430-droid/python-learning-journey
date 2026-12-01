#SHOPPING CART PROGRAM
foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy(q to quit): ")
    print([food])
    if food.lower() == "q":
        break;
    else:
        price = float(input(f"Enter the price of the {food}: " + "ruppes"))
        foods.append(food)
        prices.append(price)
print ('---------YOUR CART----------')
for food, price in zip(foods, prices):
    print(f"{food} = {price}", end=" ")

for price in prices:
    total += price

print(f"\nyour total = {total} ruppes")

print("---------------THANKS FOR SHOPPING---------------")