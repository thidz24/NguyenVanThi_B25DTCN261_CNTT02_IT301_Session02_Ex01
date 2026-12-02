from don_hang import (
    make_orders,
    add_order,
    find_order,
    count_by_district,
    total_cod,
    format_money,
    format_order,
)


def show_menu():
    """Hiển thị menu chính."""
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Hiển thị danh sách đơn và tổng tiền."""
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")

    print(
        f"Tổng: {len(orders)} đơn, "
        f"thu hộ {format_money(total_cod(orders))}"
    )


def handle_add_order(orders):
    """Xử lý chức năng thêm đơn."""
    order_code = input("Nhập mã đơn: ")
    recipient = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod = input("Nhập tiền thu hộ: ")

    try:
        new_order = add_order(
            orders,
            order_code,
            recipient,
            district,
            cod,
        )

        print(
            f"Đã thêm đơn {new_order[0]}. "
            f"Hiện có {len(orders)} đơn."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_find_order(orders):
    """Xử lý chức năng tra cứu."""
    order_code = input("Nhập mã đơn: ").strip().upper()

    found_order, comparisons = find_order(
        orders,
        order_code,
    )

    if found_order is not None:
        print(
            f"Tìm thấy: {format_order(found_order)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        print(
            f"Không tìm thấy đơn {order_code} "
            f"(đã so sánh {comparisons} mã)."
        )


def handle_count_by_district(orders):
    """Xử lý chức năng đếm đơn theo quận."""
    district = input("Nhập tên quận: ").strip()

    count = count_by_district(orders, district)

    print(f"Quận {district} có {count} đơn.")


def main():
    """Chương trình chính."""
    orders = make_orders()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        # Kiểm tra lựa chọn menu.
        if choice not in ("1", "2", "3", "4", "5"):
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập "
                "số từ 1 đến 5."
            )
            continue

        if choice == "1":
            show_orders(orders)

        elif choice == "2":
            handle_add_order(orders)

        elif choice == "3":
            handle_find_order(orders)

        elif choice == "4":
            handle_count_by_district(orders)

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()