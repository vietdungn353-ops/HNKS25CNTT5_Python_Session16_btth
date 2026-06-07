blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_bag_index(inventory, blood_id):
    for index, blood_bag in enumerate(inventory):
        if blood_bag.startswith(blood_id + "-"):
            return index
    return -1


def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("\n--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")

    for blood_bag in inventory:
        blood_id, donor_name, blood_type, volume, expiry_date = blood_bag.rsplit("-", 4)

        total_volume += int(volume)

        print(
            f"{blood_id:<6} | "
            f"{donor_name:<16} | "
            f"{blood_type:<8} | "
            f"{volume:<7} ml | "
            f"{expiry_date}"
        )

    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if not blood_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag_index(inventory, blood_id) != -1:
        print(
            f"\nLỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác."
        )
        return

    donor_name = input("Nhập tên người hiến: ").strip()

    if not donor_name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    donor_name = donor_name.title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    while True:
        volume = input("Nhập thể tích (ml): ").strip()

        if not volume.isdigit() or int(volume) <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            return

        break

    expiry_date = input(
        "Nhập ngày hết hạn (DD/MM/YYYY): "
    ).strip()

    new_blood_bag = "-".join(
        [
            blood_id,
            donor_name,
            blood_type,
            volume,
            expiry_date
        ]
    )

    inventory.append(new_blood_bag)

    print(
        f"\nThành công: Đã nhập túi máu {blood_id} vào kho!"
    )

    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_blood_bag)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input(
        "Nhập mã túi máu cần cập nhật: "
    ).strip().upper()

    if not blood_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_id)

    if index == -1:
        print(
            f"\nLỗi: Không tìm thấy túi máu {blood_id} trong kho!"
        )
        return

    new_expiry = input(
        "Nhập ngày hết hạn mới: "
    ).strip()

    blood_info = inventory[index].rsplit("-", 4)

    blood_info[4] = new_expiry

    inventory[index] = "-".join(blood_info)

    print(
        f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!"
    )


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input(
        "Nhập mã túi máu cần xuất/hủy: "
    ).strip().upper()

    if not blood_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_id)

    if index == -1:
        print(
            f"\nLỗi: Không tìm thấy túi máu {blood_id} trong kho!"
        )
        return

    inventory.pop(index)

    print(
        f"\nThành công: Đã xuất túi máu {blood_id} khỏi kho!"
    )


def display_menu():
    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")


def main():
    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            display_inventory(blood_inventory)

        elif choice == "2":
            add_blood_bag(blood_inventory)

        elif choice == "3":
            update_expiry(blood_inventory)

        elif choice == "4":
            remove_blood_bag(blood_inventory)

        elif choice == "5":
            print(
                "\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
            )


main()