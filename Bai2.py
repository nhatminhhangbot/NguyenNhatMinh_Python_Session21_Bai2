import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


class ItemNotFoundError(Exception):
    pass


class InvalidQuantityError(Exception):
    pass


def view_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")


def validate_info(drink_code_input, quantity_input):
    drink_code = drink_code_input.strip().upper()
    quantity = int(quantity_input)

    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise ItemNotFoundError()

    if quantity <= 0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError()

    drink_info = DRINK_MENU[drink_code]
    return {
        "code": drink_code,
        "name": drink_info["name"],
        "price": drink_info["price"],
        "quantity": quantity
    }


def add_to_order():
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    while True:
        drink_code_input = input("Nhập mã đồ uống: ")
        quantity_input = input("Nhập số lượng: ")

        try:
            validated_info = validate_info(drink_code_input, quantity_input)
            current_order.append(validated_info)
            print(
                f"Đã thêm {validated_info['quantity']} x {validated_info['name']} vào giỏ hàng.")
            logging.info(
                f"Added {validated_info['quantity']} of {validated_info['code']} to order")
            break
        except ValueError:
            print("Vui lòng nhập số lượng là một số nguyên!")
            logging.error("ValueError - Invalid quantity input")
        except ItemNotFoundError:
            print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        except InvalidQuantityError:
            print("Số lượng phải lớn hơn 0!")


def calculate_total(order_list):
    return sum(order["price"] * order["quantity"] for order in order_list)


def view_order():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{"Mã SP":<6} | {"Tên đồ uống":<20} | {"Đơn giá":<8} | {"Số lượng":<8} | Thành tiền")
    print("-" * 68)
    for order in current_order:
        order_total = order["price"] * order["quantity"]
        print(
            f"{order["code"]:<6} | {order["name"]:<20} | {order["price"]:,:<8} | {order["quantity"]:<8} | {order_total:,} VNĐ")
    print("-" * 68)
    total_amount = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")


def checkout():
    global current_order
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total_amount = calculate_total(current_order)
    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")
    confirm = input(
        f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ").strip().lower()
    if confirm == 'y':
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        current_order = []
        print("Giỏ hàng đã được làm trống.")
    elif confirm == 'n':
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu()
        elif choice == "2":
            add_to_order()
        elif choice == "3":
            view_order()
        elif choice == "4":
            checkout()
        elif choice == "5":
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            logging.info("Cashier logged out. System shutdown.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5!")
            logging.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()
