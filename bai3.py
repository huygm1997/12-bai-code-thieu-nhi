import random

number = random.randint(1, 999)
print("Random number:", number)

if 10 <= number <= 99:
	print("So nay co 2 chu so.")
elif 100 <= number <= 999:
	print("TSo nay co 3 chu so.")
else:
	print("So nay khong co 2 hoac 3 chu so.")
