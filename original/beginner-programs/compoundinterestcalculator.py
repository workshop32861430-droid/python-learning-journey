import math
principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = float(input('Enter the principle amount: \n'))
    if principle <= 0:
        print('principle can not be less than zero')

while rate <= 0:
    rate = float(input('Enter the Intrest rate: \n'))
    if rate <= 0:
        print('Intrest rate can not be less than zero')

while time <= 0:
    time = float(input('Enter the time in years: \n'))
    if time <= 0:
        print('time can not be less than zero')

print(f'principle = {principle}')
print(f'Intresr rate = {rate}')
print(f'time = {time}')

A = principle*pow((1 + (rate / 100)), time)

print(f'Final Amount = {A:.2f}')