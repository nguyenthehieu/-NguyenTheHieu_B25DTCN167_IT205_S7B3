raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    match int(choice):
        case 1:
            print("\nDữ liệu gốc:")
            print(raw_data)

        case 2:
            employees = raw_data.split("|")

            for employee in employees:
                fields = employee.split(";")
                emp_id = fields[0].strip().upper()
                name = fields[1].strip().title()
                phone = fields[2].strip()
                phone = phone.replace("-", "")

                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                department = fields[3].strip().upper()

                print(f"ID: {emp_id}\n Họ tên:{name}\n Số điện thoại: {phone}\n Phòng ban:{department}\n")

        case 3:

            keyword = input("Nhập mã nhân viên cần tìm: ")
            keyword = keyword.strip().upper()
            employees = raw_data.split("|")

            found = False

            for employee in employees:
                fields = employee.split(";")
                emp_id = fields[0].strip().upper()
                name = fields[1].strip().title()
                phone = fields[2].strip()
                phone = phone.replace("-", "")

                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                department = fields[3].strip().upper()

                if emp_id == keyword:
                    found = True

                    print("\n===== THÔNG TIN NHÂN VIÊN =====")
                    print("ID:", emp_id)
                    print("Họ tên:", name)
                    print("SĐT:", phone)
                    print("Phòng ban:", department)

                    break

            if not found:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")