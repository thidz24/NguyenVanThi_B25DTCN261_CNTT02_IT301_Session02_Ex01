SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao độc lập của danh sách đơn mẫu."""
    return [order.copy() for order in SAMPLE_ORDERS]


def normalize_code(order_code):
    """Chuẩn hóa mã đơn."""
    return str(order_code).strip().upper()


def format_money(amount):
    """Định dạng tiền Việt Nam."""
    return f"{int(amount):,}".replace(",", ".") + "đ"


def add_order(orders, order_code, recipient, district, cod):
    """Thêm đơn mới nếu dữ liệu hợp lệ.

    Raises:
        ValueError: Mã đơn không được để trống.
        ValueError: Mã đơn đã tồn tại.
        ValueError: Người nhận không được để trống.
        ValueError: Quận không được để trống.
        ValueError: Tiền thu hộ phải là số nguyên không âm.
    """
    code = normalize_code(order_code)
    name = str(recipient).strip()
    area = str(district).strip()

    if not code:
        raise ValueError("Mã đơn không được để trống.")

    for order in orders:
        if normalize_code(order[0]) == code:
            raise ValueError("Mã đơn đã tồn tại.")

    if not name:
        raise ValueError("Người nhận không được để trống.")

    if not area:
        raise ValueError("Quận không được để trống.")

    # Chỉ chấp nhận chuỗi biểu diễn số nguyên không âm.
    try:
        cod_text = str(cod).strip()

        if not cod_text.isdigit():
            raise ValueError

        cod_value = int(cod_text)

    except (ValueError, TypeError):
        raise ValueError(
            "Tiền thu hộ phải là số nguyên không âm."
        )

    new_order = [code, name, area, cod_value]
    orders.append(new_order)

    return new_order


def find_order(orders, order_code):
    """Tìm đơn tuần tự, trả về đơn và số lần so sánh."""
    target_code = normalize_code(order_code)
    comparisons = 0

    for order in orders:
        comparisons += 1

        if normalize_code(order[0]) == target_code:
            return order, comparisons

    return None, comparisons


def count_by_district(orders, district):
    """Đếm đơn theo quận, không phân biệt hoa thường."""
    target_district = str(district).strip().casefold()

    count = 0

    for order in orders:
        if str(order[2]).strip().casefold() == target_district:
            count += 1

    return count


def total_cod(orders):
    """Tính tổng tiền thu hộ."""
    total = 0

    for order in orders:
        total += order[3]

    return total


def format_order(order):
    """Định dạng thông tin một đơn hàng."""
    return (
        f"{order[0]} | {order[1]} | {order[2]} | "
        f"{format_money(order[3])}"
    )