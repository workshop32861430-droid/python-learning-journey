import math
c = input('Select the operator you want(+,-,*,/): ')
a = float(input("Enter your 1st number: "))
b = float(input("Enter your 2st number: "))

if c == "+":
    d = a + b
    print(f'result:{d}')
elif c == "-":
    e = a - b
    print(f'result:{e}')
elif c == "*":
    f = a * b
    print(f'result:{f}')
elif c == "/":
    g = a // b
    print(f'result:{g}')
else:
    print('Wrong input')