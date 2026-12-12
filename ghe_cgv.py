"""Module quản lý sơ đồ ghế phòng chiếu CGV (CGV Seat Map CLI)."""


def make_hall(rows, cols):
    """Tạo sơ đồ phòng chiếu gồm rows hàng và cols ghế mỗi hàng (mỗi hàng là list riêng)."""
    # Dùng list comprehension để mỗi hàng là một list độc lập, tránh lỗi tham chiếu chung hàng
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Tạo phòng mẫu 5 hàng x 10 ghế với các ghế đã đặt sẵn."""
    hall = make_hall(5, 10)
    preset_seats = ["A3", "A4", "C5", "C6", "C7", "E1"]
    for seat in preset_seats:
        r_idx = ord(seat[0]) - ord("A")
        c_idx = int(seat[1:]) - 1
        hall[r_idx][c_idx] = "X"
    return hall


def render(hall):
    """Vẽ sơ đồ ghế phòng chiếu ra màn hình."""
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0
    for r_idx in range(num_rows):
        row_label = chr(ord("A") + r_idx)
        seats_str = " ".join(hall[r_idx])
        print(f"{row_label}  {seats_str}")
    if num_cols > 0:
        print("   ======MÀN HÌNH=====")


def parse_seat(code, num_rows, num_cols):
    """
    Chuyển tên ghế (ví dụ 'C5' hoặc 'c5') thành (row_idx, col_idx, normalized_code).
    Trả về (True, (r_idx, c_idx, norm)) nếu hợp lệ,
    hoặc (False, thông_báo_lỗi) nếu sai định dạng / ngoài phòng.
    """
    if not isinstance(code, str):
        return False, "Lỗi: Ghế không hợp lệ"

    cleaned = code.strip().upper()
    # Phải có ít nhất 2 ký tự: 1 chữ cái đầu và phần số phía sau
    if len(cleaned) < 2:
        return False, "Lỗi: Ghế không hợp lệ"

    row_char = cleaned[0]
    col_part = cleaned[1:]

    if not ("A" <= row_char <= "Z"):
        return False, "Lỗi: Ghế không hợp lệ"

    if not col_part.isdigit():
        return False, "Lỗi: Ghế không hợp lệ"

    row_idx = ord(row_char) - ord("A")
    seat_num = int(col_part)

    # Kiểm tra có nằm trong giới hạn hàng và cột của phòng chiếu không
    if row_idx < 0 or row_idx >= num_rows or seat_num < 1 or seat_num > num_cols:
        return False, "Lỗi: Ghế ngoài phòng chiếu"

    col_idx = seat_num - 1
    normalized = f"{row_char}{seat_num}"
    return True, (row_idx, col_idx, normalized)


def book(hall, code):
    """Đặt ghế theo mã ghế. Trả về (thành_công, thông_báo)."""
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    valid, result = parse_seat(code, num_rows, num_cols)
    if not valid:
        return False, result

    r_idx, c_idx, normalized = result
    if hall[r_idx][c_idx] == "X":
        return False, f"Lỗi: Ghế {normalized} đã có người đặt"

    hall[r_idx][c_idx] = "X"
    return True, f"Đã đặt ghế {normalized}."


def cancel(hall, code):
    """Hủy đặt ghế theo mã ghế. Trả về (thành_công, thông_báo)."""
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    valid, result = parse_seat(code, num_rows, num_cols)
    if not valid:
        return False, result

    r_idx, c_idx, normalized = result
    if hall[r_idx][c_idx] == ".":
        return False, f"Lỗi: Ghế {normalized} chưa được đặt"

    hall[r_idx][c_idx] = "."
    return True, f"Đã hủy ghế {normalized}."


def free_count(hall):
    """Đếm tổng số ghế trống ('.') trong phòng."""
    count = 0
    for row in hall:
        for cell in row:
            if cell == ".":
                count += 1
    return count


def find_block(hall, k):
    """
    Tìm khối k ghế trống liền nhau đầu tiên (hàng A trước, trái sang phải).
    Mỗi hàng chỉ duyệt một lượt. Trả về (ghế_đầu, ghế_cuối) hoặc None.
    """
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > 10:
        return None

    for r_idx, row in enumerate(hall):
        row_label = chr(ord("A") + r_idx)
        streak = 0
        start_col = 0

        for c_idx, cell in enumerate(row):
            if cell == ".":
                if streak == 0:
                    start_col = c_idx
                streak += 1
                if streak == k:
                    first_seat = f"{row_label}{start_col + 1}"
                    last_seat = f"{row_label}{c_idx + 1}"
                    return (first_seat, last_seat)
            else:
                streak = 0

    return None