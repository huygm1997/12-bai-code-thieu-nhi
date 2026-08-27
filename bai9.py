import math
import datetime
toan = float(input("Nhap diem toan: "))
van = float(input("Nhap diem van: "))
anh = float (input("Nhap diem anh: "))
diem_tb = (toan + van + anh) / 3
print("Diem trung binh:", diem_tb)
ten = input("Nhap ten hoc sinh: ")
if diem_tb >= 8:
    print(ten, "hoc sinh gioi")
if diem_tb >= 6.5 and diem_tb < 8:
    print(ten, "hoc sinh kha")
if diem_tb >= 5 and diem_tb < 6.5:
    print(ten, "hoc sinh trung binh")
if diem_tb < 5:
    print(ten, "hoc sinh yeu")
print("Diem toan:", toan)
print("Diem van:", van)
print("Diem anh:", anh)
ngay_sinh = input("Nhap ngay sinh (dd/mm/yyyy): ")
try:
    ngay_sinh_date = datetime.datetime.strptime(ngay_sinh, "%d/%m/%Y")
    print("Ngay sinh:", ngay_sinh_date.strftime("%d/%m/%Y"))
except ValueError:
    print("Ngay sinh khong hop le. Vui long nhap theo dinh dang dd/mm/yyyy.")
thong_tin = input("Nhap thong tin hoc sinh: ")
print("Thong tin hoc sinh:", thong_tin)

