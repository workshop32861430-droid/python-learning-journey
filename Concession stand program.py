#28 November 2026
#Smart Inventory Management System
Market = []
low_stock_thershold = 5
class market:
    def __init__(self,id,name,quantity,price):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price

    
def add():
    id = input("\nEnter Product ID: ")
    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = int(input("Enter Price Per Unit:"))
    Market.append(market(id,name,quantity,price))
    print("\nProduct added successfully!")

def uptade():
    pid = input("\nEnter the Product ID tha you want to uptade : ").strip()
    for item in Market:
        if item.id == pid :
            item.name = input("\nEnter the new product name:")
            item.quantity = int(input("Enter New Quantity:"))
            item.price = int(input("Enter the new price of the product:"))
            print("\nProduct Updated Successfully!")
        else:
            print("\nProduct was not found")

def purchase():
    pid = input("\nEnter the Product ID tha you want to purchase : ").strip()
    for item in Market:
                if item.id == pid :
                        
                    qty= int(input("Enter the required Quantity :"))
                    item.quantity += qty
                        
                    print("\nProduct Purchased Successfully!")
                    print(f"Updated Stock: {item.quantity}")
                else:
                    print("\nProduct was not found")

def sell():
    pid = input("\nEnter the Product ID tha you want to sell : ").strip()
    for item in Market:
                if item.id == pid :
                                 
                    qty= int(input("Enter the Quantity to sell:"))
                    if qty <= item.quantity:
                        item.quantity -= qty
                        print("Purchase Successful!")
                        print(f"Remaining Stock: {item.quantity}")
                    else:
                        print("\nInsufficient Stock!")         
                        
    else:
                    print("\nProduct was not found")

def  display():
         print("\n========    Product Inventry    ========")
         print(f"{"ID":<6} {"Name":<10} {"Quantity":<11} {"Price"}")
         for item in Market:
              print(f"{item.id:<6} {item.name:<10} {item.quantity:<11} {item.price}")

def calculate_value():
        total = 0
        for item in Market:
            total += item.quantity * item.price
        print(f"\nTotal Inventory Value: Rs. {total}")

def Highest_value():
        if not Market:
              print("\nInventory is empty!")
        else:
             top_item = Market[0]
        for item in Market:
            if (item.quantity*item.price) > (top_item.quantiity*top_item.price):
                 top_item = item

        print("\n========    Highest Stock Value Product    ========")
        print(f"Product ID: {top_item.id}")
        print(f"Name: {top_item.name}")
        print(f"Stock Value: Rs.{top_item.quantity*top_item.price}")

def low_stock():
         print("\n========    Low Stock Alert    ========")
         found = False
         for item in Market:
              if item.quantity < low_stock_thershold:
                   print(f"{item.name} - Only {item.quantity} units remaining")
                   found = True
         if not found:
              print("All products have sufficient stock.")

def search():
         pid = input("\nEnter Product ID:")
         for item in Market:
              if item.id == pid:
                   print("\nProduct Found")
                   print(f"Name: {item.name}")
                   print(f'Quantity: {item.quantity}')
                   print(f"Price: Rs.{item.price}")
              else:
                   print("\nProduct not found")

print("==========        SMART INVENTORY SYSTEM        ==========")
print("1.Add Product\n" \
"2.Uptade Product\n" \
"3.Purchase Stock\n" \
"4.Sell Product\n" \
"5.Display all products\n" \
"6.Calculate Inventory Products\n" \
"7.Highest Stock Value Product\n" \
"8.Low Stock Alert\n" \
"9.Search Product\n" \
"10.Exit \n")

while True:
     choice = input("\nEnter Choice:").strip()

     match choice:
          case "1":
               add()
          case "2":
               uptade()
          case "3":
               purchase()
          case "4":
               sell()
          case "5":
               display()
          case "6":
               calculate_value()
          case "7":
               Highest_value()
          case "8":
               low_stock()
          case "9":
               search()
          case "10":
               print("\nExiting Inventory System...\n Thank You!")
               break
          case _:
               print("\nInvalid Choice! Please enter 1-10")
               
               
          

        
         
         



    

    
        
