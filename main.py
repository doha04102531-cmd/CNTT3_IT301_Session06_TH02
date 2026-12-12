"""Chương trình CLI quản lý sơ đồ ghế CGV Vincom Bà Triệu - Phòng 3."""

from ghe_cgv import book, cancel, find_block, free_count, make_sample_hall, render


def parse_group_size(raw_value):
    """Kiểm tra số người k có phải số nguyên từ 1 đến 10 hay không."""
    text = raw_value.strip()
    if not text or not text.isdigit():
        return None
    value = int(text)
    if 1 <= value <= 10:
        return value
    return None


def print_menu():
    """In tiêu đề và menu chính."""
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def run():
    """Chạy vòng lặp menu chính của ứng dụng."""
    hall = make_sample_hall()
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0
    total_seats = num_rows * num_cols

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            render(hall)
            print(f"Còn trống {free_count(hall)}/{total_seats} ghế")
        elif choice == "2":
            seat_code = input("Ghế (ví dụ C5): ")
            _, message = book(hall, seat_code)
            print(message)
        elif choice == "3":
            seat_code = input("Ghế (ví dụ C5): ")
            _, message = cancel(hall, seat_code)
            print(message)
        elif choice == "4":
            raw_k = input("Số người: ")
            k = parse_group_size(raw_k)
            if k is None:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            else:
                block = find_block(hall, k)
                if block is None:
                    print("Không còn đủ ghế liền nhau")
                else:
                    print(f"Gợi ý: {block[0]} đến {block[1]}")
        elif choice == "5":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()