from pos_logic import DRINK_MENU, calculate_total

def write_log(content):
    print(f"2026-06-15 23:36:00 - {content}")

current_order = []

while True:
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn\n2. Thêm món vào giỏ\n3. Xem giỏ hàng & Tính tổng tiền\n4. Thanh toán\n5. Thoát")
    choice = input("Chọn chức năng (1-5): ")

    if choice == '1':
        print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
        for k, v in DRINK_MENU.items():
            print(f"[{k}] - {v['name']} - {v['price']:,} VNĐ")

    elif choice == '2':
        code = input("Nhập mã đồ uống: ").upper().strip()
        try:
            if code not in DRINK_MENU:
                write_log("WARNING - ItemNotFoundError - Code: " + code)
                print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
                continue
            
            qty_raw = input("Nhập số lượng: ")
            if not qty_raw.isdigit():
                write_log("ERROR - ValueError - Invalid quantity input")
                print("Vui lòng nhập số lượng là một số nguyên!")
                continue
            
            qty = int(qty_raw)
            if qty <= 0:
                write_log("WARNING - InvalidQuantityError - Quantity: " + str(qty))
                print("Số lượng phải lớn hơn 0!")
                continue
            
            current_order.append({"code": code, **DRINK_MENU[code], "quantity": qty})
            write_log("INFO - Added " + str(qty) + " of " + code + " to order")
            print(f"Đã thêm {qty} x {DRINK_MENU[code]['name']} vào giỏ hàng.")
        except:
            print("Lỗi hệ thống!")

    elif choice == '3':
        if not current_order:
            print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        else:
            print("\n--- GIỎ HÀNG HIỆN TẠI ---")
            print("Mã SP | Tên đồ uống         | Đơn giá  | SL | Thành tiền")
            print("-" * 60)
            for item in current_order:
                print(f"{item['code']:<5} | {item['name']:<19} | {item['price']:<8,} | {item['quantity']:<2} | {item['price']*item['quantity']:,} VNĐ")
            print("-" * 60)
            print(f"Tổng tiền cần thanh toán: {calculate_total(current_order):,} VNĐ")

    elif choice == '4':
        if not current_order:
            print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        else:
            total = calculate_total(current_order)
            confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ")
            if confirm.lower() == 'y':
                write_log("INFO - Checkout successful")
                print("Thanh toán thành công.")
                current_order = []
            else:
                print("Lựa chọn không hợp lệ hoặc đã hủy thanh toán.")

    elif choice == '5':
        write_log("INFO - Cashier logged out. System shutdown.")
        print("Đã thoát ca làm việc. Hẹn gặp lại!")
        break