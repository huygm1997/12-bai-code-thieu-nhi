import math

hour = int(input("Nhap gio: "))
minute = int(input("Nhap phut: "))

if not 0 <= hour <= 23 or not 0 <= minute <= 59:
	print("Thoi gian khong hop le.")
else:
	hour_angle = (hour % 12) * 30 + minute * 0.5
	minute_angle = minute * 6
	angle_in_degrees = abs(hour_angle - minute_angle)
	angle_in_degrees = min(angle_in_degrees, 360 - angle_in_degrees)
	angle_in_radians = angle_in_degrees * math.pi / 180

	print("Do lon goc giua hai kim (radian):", angle_in_radians)
