"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")

        elif choice == "2":
            seat = input("Ghế (ví dụ C5): ")
            try:
                booked_seat = book(hall, seat)
                print(f"Đã đặt ghế {booked_seat}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            seat = input("Ghế (ví dụ C5): ")
            try:
                canceled_seat = cancel(hall, seat)
                print(f"Đã hủy ghế {canceled_seat}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            k_input = input("Số người: ").strip()
            if not k_input.isdigit() or not (1 <= int(k_input) <= 10):
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            else:
                k = int(k_input)
                result = find_block(hall, k)
                if result:
                    print(f"Gợi ý: {result[0]} đến {result[1]}")
                else:
                    print("Không còn đủ ghế liền nhau.")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()