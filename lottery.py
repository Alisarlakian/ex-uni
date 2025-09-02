import random

# Create a list of numbers
phone_numbers = []
pre = "09"
num = int(input("how many times must loop run:"))
winners = int(input("how many winner should we have:"))
winners_list = []
for i in range(num):
    numbers = random.randint(100_000_000, 999_999_999)
    phone_number = f'{pre}{numbers}'
    phone_numbers.append(phone_number)

for i in range(winners):
    winner = random.choice(phone_numbers)
    winners_list.append(winner)
stars = '***'

# Concatenation
# winner = first_4_digits + stars + last_3_numbers

[print('The winner is: ', i[:4], stars, i[-3:],sep='') for i in winners_list]
