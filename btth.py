number_employees = int(input("Nhập số lượng nhân viên: "))
i= 0
while i <= number_employees:
    if i == number_employees:
        question = input("Tiếp tục chương trình? (y/n):")
        if question == "y":
            number_employees = int(input("Nhap so luong nhan vien:"))
        if question == "n":
            print("Chương trinh ket thúc")
            exit()

name_emp = input("Tên Nhân Viên:")
number_work_day = int(input("So ngay đi làm: "))
if number_work_day < 20:
    text = "Can cai thien chuyen can"
elif number_work_day >= 20:
    text = "Nhan vien chuyen can tot"

print("Thông tin nhân viên")
print(f"Tên: {name_emp}")
print(f"So ngay di lam: {number_work_day}")
print(f"{text}")
i += 1