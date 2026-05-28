branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [
    True,
    True,
    False,
    True,
    False
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":

        print("\n===== BÁO CÁO DOANH THU =====")

        print(f"{'STT':<5}{'Tên chi nhánh':<35}{'Doanh thu':<20}{'Trạng thái'}")

        for i in range(len(branch_names)):

            if target_achieved[i] == True:
                status = "Đạt"
            else:
                status = "Không Đạt"

            print(f"{i + 1:<5}{branch_names[i]:<35}{daily_revenues[i]:<20,}{status}")

        total_revenue = sum(daily_revenues)

        print("-" * 75)
        print(f"Tổng doanh thu: {total_revenue:,} VNĐ")

    elif choice == "2":

        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n===== CHI NHÁNH DOANH THU CAO NHẤT =====")
        print(f"Tên chi nhánh: {branch_names[max_index]}")
        print(f"Doanh thu: {max_revenue:,} VNĐ")

        print("\n===== CHI NHÁNH DOANH THU THẤP NHẤT =====")
        print(f"Tên chi nhánh: {branch_names[min_index]}")
        print(f"Doanh thu: {min_revenue:,} VNĐ")

    elif choice == "3":

        failed_branches = []

        for i in range(len(branch_names)):

            if target_achieved[i] == False:

                failed_branches.append(branch_names[i])

        print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")
        print(failed_branches)

    elif choice == "4":

        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break

    else:

        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")