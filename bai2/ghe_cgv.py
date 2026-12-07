"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if not (isinstance(rows, int) and isinstance(cols, int)):
        raise ValueError("Kích thước phòng không hợp lệ")
    if not (1 <= rows <= 26 and 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    screen_label = "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")
    lines.append(f"   {screen_label}")
    return "\n".join(lines)


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    raw = text.strip()
    if len(raw) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_char = raw[0]
    if not row_char.isalpha():
        raise ValueError("Ghế không hợp lệ")

    col_str = raw[1:]
    if not col_str.isdigit():
        raise ValueError("Ghế không hợp lệ")

    r = ord(row_char.upper()) - ord("A")
    col_num = int(col_str)

    if col_num <= 0:
        raise ValueError("Ghế ngoài phòng chiếu")

    c = col_num - 1

    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    if not (0 <= r < num_rows and 0 <= c < num_cols):
        raise ValueError("Ghế ngoài phòng chiếu")

    return (r, c)


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    r, c = parse_seat(hall, text)
    std_name = f"{chr(65 + r)}{c + 1}"

    if hall[r][c] == "X":
        raise ValueError(f"Ghế {std_name} đã có người đặt")

    hall[r][c] = "X"
    return std_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    r, c = parse_seat(hall, text)
    std_name = f"{chr(65 + r)}{c + 1}"

    if hall[r][c] == ".":
        raise ValueError(f"Ghế {std_name} chưa được đặt")

    hall[r][c] = "."
    return std_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    rows = len(hall)
    cols = len(hall[0]) if rows > 0 else 0
    total = rows * cols
    free = sum(row.count(".") for row in hall)
    return (free, total)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if not isinstance(k, int) or k <= 0:
        return None

    num_rows = len(hall)
    if num_rows == 0:
        return None
    num_cols = len(hall[0])

    if k > num_cols:
        return None

    for r, row in enumerate(hall):
        streak = 0
        for c, val in enumerate(row):
            if val == ".":
                streak += 1
                if streak == k:
                    start_c = c - k + 1
                    end_c = c
                    start_name = f"{chr(65 + r)}{start_c + 1}"
                    end_name = f"{chr(65 + r)}{end_c + 1}"
                    return (start_name, end_name)
            else:
                streak = 0

    return None