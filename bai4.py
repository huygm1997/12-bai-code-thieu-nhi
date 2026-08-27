import random

number = random.randint(-100, 100)
print("Random number:", number)

if number < 0:
    print("So nay la so am.")
elif number > 0:
    print("So nay la so duong.")
else:
    print("So nay la so 0.")

if number >=-99 and number <= 99:
    print("So nay co 2 chu so.")
else:   
    print("So nay khong co 2 chu so.")