import math

a = 1
b = 5
c = 6

print("Phuong trinh: x^2 + 5x + 6 = 0")
print("Buoc 1: a =", a, ", b =", b, ", c =", c)

delta = b ** 2 - 4 * a * c
print("Buoc 2: Delta = b^2 - 4ac =", b, "^2 - 4 *", a, "*", c, "=", delta)

print("Buoc 3: Kiem tra Delta")
if delta < 0:
	print("Delta < 0 nen phuong trinh vo nghiem.")
elif delta == 0:
	print("Delta = 0 nen phuong trinh co nghiem kep.")
	x = -b / (2 * a)
	print("Nghiem kep: x =", x)
else:
	print("Delta > 0 nen phuong trinh co hai nghiem phan biet.")
	x1 = (-b + math.sqrt(delta)) / (2 * a)
	x2 = (-b - math.sqrt(delta)) / (2 * a)
	print("Buoc 4: x1 = (-b + sqrt(Delta)) / (2a) =", x1)
	print("        x2 = (-b - sqrt(Delta)) / (2a) =", x2)