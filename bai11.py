from datetime import date, datetime

ngay_sinh = input("Nhap ngay sinh (dd/mm/yyyy): ")
try:
    ngay_sinh_date = datetime.strptime(ngay_sinh, "%d/%m/%Y").date()
    hom_nay = date.today()

    if ngay_sinh_date > hom_nay:
        print("Ngay sinh khong the o tuong lai.")
    else:
        ten_thu = [
            "Thu Hai", "Thu Ba", "Thu Tu", "Thu Nam",
            "Thu Sau", "Thu Bay", "Chu Nhat"
        ]
        ten_thang = [
            "Thang Mot", "Thang Hai", "Thang Ba", "Thang Tu",
            "Thang Nam", "Thang Sau", "Thang Bay", "Thang Tam",
            "Thang Chin", "Thang Muoi", "Thang Muoi Mot", "Thang Muoi Hai"
        ]

        tuoi = hom_nay.year - ngay_sinh_date.year
        if (hom_nay.month, hom_nay.day) < (ngay_sinh_date.month, ngay_sinh_date.day):
            tuoi -= 1

        print("Ngay sinh:", ngay_sinh_date.strftime("%d/%m/%Y"))
        print("Ten ngay trong tuan:", ten_thu[ngay_sinh_date.weekday()])
        print("Ten thang:", ten_thang[ngay_sinh_date.month - 1])
        print("Tuoi hien tai:", tuoi)
except ValueError:
    print("Ngay sinh khong hop le. Vui long nhap theo dinh dang dd/mm/yyyy.")