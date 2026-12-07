"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    # 1. Chuẩn hóa chuỗi mã đơn: loại bỏ khoảng trắng thừa hai đầu và đưa về chữ in hoa
    clean_code = code.strip().upper()

    # 2. Kiểm tra định dạng mã đơn: đúng 6 ký tự, bắt đầu bằng "PC", 4 ký tự sau là số
    if len(clean_code) != 6 or not clean_code.startswith("PC") or not clean_code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # 3. Kiểm tra số tiền: phải là các ký tự số nguyên và giá trị phải > 0
    clean_amount = amount_text.strip()
    if not clean_amount.isdigit() or int(clean_amount) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(clean_amount)
    new_order = [clean_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    clean_code = code.strip().upper()
    cancelled_count = 0

    # Duyệt qua danh sách và chuyển tất cả các đơn trùng mã đang "MOI" thành "HUY"
    for order in orders:
        if order[0] == clean_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1

    # Nếu không tìm thấy đơn nào đang ở trạng thái "MOI" thì báo lỗi
    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {clean_code} đang chờ")

    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    n = len(orders)
    write_idx = 0
    assign_count = 0
    cancelled_items = []

    # Duyệt 1 lượt: dồn đơn "MOI" lên đầu bằng con trỏ write_idx, lưu tạm đơn "HUY"
    for read_idx in range(n):
        if orders[read_idx][1] == "MOI":
            orders[write_idx] = orders[read_idx]
            assign_count += 1
            write_idx += 1
        else:
            cancelled_items.append(orders[read_idx])

    # Ghi lại các đơn "HUY" vào nửa sau danh sách
    for item in cancelled_items:
        orders[write_idx] = item
        assign_count += 1
        write_idx += 1

    # Số đơn "MOI" còn hiệu lực là tổng số đơn trừ đi số đơn hủy
    kept_count = n - len(cancelled_items)
    return (kept_count, assign_count)


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    n = len(orders)
    write_idx = 0

    # Dùng 2 con trỏ: read_idx đọc từng phần tử, write_idx ghi đè các đơn "MOI" lên đầu
    for read_idx in range(n):
        if orders[read_idx][1] == "MOI":
            orders[write_idx] = orders[read_idx]
            write_idx += 1

    removed_count = n - write_idx
    # Cắt toàn bộ phần đuôi dư thừa một lần duy nhất bằng del
    del orders[write_idx:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    n = len(orders)
    if n <= 1:
        return 0

    # write_idx bắt đầu từ 1 vì phần tử đầu tiên (vị trí 0) luôn được giữ lại
    write_idx = 1
    for read_idx in range(1, n):
        # Nếu đơn đọc hiện tại có mã khác với đơn vừa ghi nhận liền trước (ở write_idx - 1)
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            orders[write_idx] = orders[read_idx]
            write_idx += 1

    removed_count = n - write_idx
    del orders[write_idx:]
    return removed_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1

    # Dùng 2 chỉ số đi từ hai đầu, tráo đổi trực tiếp các cặp phần tử đối xứng
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1