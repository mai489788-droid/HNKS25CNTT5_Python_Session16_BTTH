def find_blood_bag_index(inventory, bag_id):
    clean_id = bag_id.strip().upper()
    for index, bag in enumerate(inventory):
        info = bag.split('-')
        if info[0] == clean_id:
            return index
    return -1

def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        info = bag.split('-')
        ma_tui = info[0]
        nguoi_hien = info[1]
        nhom_mau = info[2]
        the_tich = int(info[3])
        ngay_het_han = info[4]
        
        total_volume += the_tich
        print(f"{ma_tui:<7} | {nguoi_hien:<16} | {nhom_mau:<8} | {the_tich} ml   | {ngay_het_han}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    bag_id_input = input("Nhập mã túi máu mới: ")
    ma_tui = bag_id_input.strip().upper()
    if not ma_tui:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    if find_blood_bag_index(inventory, ma_tui) != -1:
        print(f"\nLỗi: Mã túi máu {ma_tui} đã tồn tại! Vui lòng nhập mã khác.")
        return

    name_input = input("Nhập tên người hiến: ").strip()
    if not name_input:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    nguoi_hien = " ".join(name_input.split()).title()

    nhom_mau = input("Nhập nhóm máu: ").strip().upper()
    if not nhom_mau:
        print("\nLỗi: Nhóm máu không được để trống!")
        return

    the_tich_input = input("Nhập thể tích (ml): ").strip()
    if not the_tich_input.isdigit() or int(the_tich_input) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    the_tich = the_tich_input

    ngay_het_han = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not ngay_het_han:
        print("\nLỗi: Ngày hết hạn không được để trống!")
        return

    new_bag = "-".join([ma_tui, nguoi_hien, nhom_mau, the_tich, ngay_het_han])
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {ma_tui} vào kho!")
    print(f"\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:\n{new_bag}")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id.upper()} trong kho!")
        return

    ngay_het_han_moi = input("Nhập ngày hết hạn mới: ").strip()
    if not ngay_het_han_moi:
        print("\nLỗi: Ngày hết hạn mới không hợp lệ!")
        return

    info = inventory[index].split('-')
    info[4] = ngay_het_han_moi
    updated_bag = "-".join(info)
    inventory[index] = updated_bag
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {info[0]}!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id.upper()} trong kho!")
        return

    removed_bag = inventory.pop(index)
    ma_tui_da_xoa = removed_bag.split('-')[0]
    print(f"\nThành công: Đã xuất túi máu {ma_tui_da_xoa} khỏi kho!")

def main():
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()