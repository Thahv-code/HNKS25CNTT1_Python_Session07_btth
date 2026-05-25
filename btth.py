raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    print("===== HE THONG Xu LY THANH VIEN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = input("Nhap lua chon: ").strip()

    match choice:
        case "1":
            print(raw_input)
        case "2":
            print("[KET QUA CHUAN HOA GIU LIEU]")
            member = raw_input.split(";")
            name = member[0].strip().title()
            old = member[1].strip()

            print(f"Ho va ten: {name}")
            print(f"Tuoi hien tai: {old}")
        case "3":
            new = raw_input.split(";")
            name = new[0].strip().title()
            year = str(new[-1]).strip()
            word = name.split()
            new_id = (word[-1]).upper() + year[2:4]
            email =(word[0][0] + word[1][0] + word[-1]).lower() + "@company.com"

            print("================================")
            print("=======The thanh vien moi=======")
            print("================================")

            print(f"Ho va ten: {name}")
            print(f"Ma ID: {new_id}")
            print(f"Email: {email}")
            print("================================")

        case "4":
            print("Thoat chuong trinh")
            break