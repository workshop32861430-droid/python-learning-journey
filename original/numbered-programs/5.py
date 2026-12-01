# 25th November 2026 (1)

#a = [10,20,30]
#b = a
#c = a.copy()

#a[0] = 100
#b.append(40)
#c[1] = 200

#print(a) # a is coisdered as a list cotaining three elements
#print(b)  # is says a and b have same entries i.e, do commons funtions like a clones and also equal impact
#print(c)   # c just copy the entries from a then their is relation breaks with a
#print(a is b)  # it verifies True or False as i told you both are clones then both are same so True
#print(a is c)   # as i told you befor after copying it breaks the relation or independent , both travel in two
                 #differnt paths so False

# 25th November 2026  (2)
# ELECTRICITY BILLING SYSTEM
class Electricity_Bill:
    def __init__ (self,name,units):
        self.name = name
        self.unit = units
        self.slab1 = 0.0
        self.slab2 = 0.0
        self.slab3 = 0.0
        self.total = 0.0
        self.avg_cost = 0.0

    def calculate(self):
        if self.unit <= 100:
            self.slab1 = self.units * 2
        elif self.unit <= 200:
            self.slab1 = 100*2
            self.slab2 = (self.unit - 100)*3
        else:
            self.slab1 = 100*2
            self.slab2 = 100*3
            self.slab3 = (self.unit - 200)*5

        self.total = self.slab1 + self.slab2 + self.slab3

        if self.unit > 0:
            self.avg_cost = self.total / self.unit
        else:
            self.avg_cost = 0.0


    def display_bill(self):
        rem_units = max(0, self.unit - 200)
        x = print("=================== -  ELECTRICITY BILL -  ===================")
        print(f"Consumer Name                      : {self.name}")
        print(f"Units consumed                     : {self.unit:.2f}")
        print(f"First 100 Units                    : {self.slab1:.2f} ruppees")
        print(f"Next 100 Units                     : {self.slab2:.2f} ruppees")
        print(f"Remaining ({rem_units:.0f}) Units  : {self.slab3:.2f} ruppees")
        print("-"*63)
        print(f"Total Bill                         : {self.total:.2f} ruppees")
        print(f"Average Cost/Unit                   : {self.avg_cost:.2f} ruppees")
        print("="*63)


def main():
    name = input("Enter consumer name:").strip()
    try:
        units = float(input("Enter electricity units consumed:"))
    except ValueError:
        print("Error: Please enter a valid numeric value for units.")

    if units < 0:
        print("Error: Electricity units consumed cannot be negative.")
        return

    bill = Electricity_Bill(name,units)
    bill.calculate()
    bill.display_bill()

if __name__ == "__main__":
    main()



    







