# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế|Lựa chọn menu 1 (str) |Lưới ghế từng hàng (A..), dòng ======MÀN HÌNH=====, và Còn trống <a>/<n> ghế|Nhập menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
|2. Đặt ghế (book)|Mã ghế str (ví dụ C5, a5)|Đã đặt ghế <GHẾ>. (ví dụ Đã đặt ghế A5.)|- Sai định dạng (5B, CC5, rỗng): Lỗi: Ghế không hợp lệ


- Ngoài phòng (F1, A11, A0): Lỗi: Ghế ngoài phòng chiếu


- Đã đặt ("X"): Lỗi: Ghế <GHẾ> đã có người đặt|

## 2. Luồng chương trình
Khởi tạo hall = make_sample_hall() (phòng 5 hàng × 10 ghế, đặt sẵn A3, A4, C5, C6, C7, E1) và total_seats = len(hall) * len(hall[0]).

Lặp lại cho đến khi chọn 5:

In menu ===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 ===== với các mục 1 đến 5.

Đọc choice = input("Chọn chức năng (1-5): ").strip().

Nếu choice == "1": gọi render(hall) và in Còn trống {free_count(hall)}/{total_seats} ghế.

Nếu choice == "2": đọc seat = input("Ghế (ví dụ C5): "), gọi _, msg = book(hall, seat), in msg.

Nếu choice == "3": đọc seat = input("Ghế (ví dụ C5): "), gọi _, msg = cancel(hall, seat), in msg.

Nếu choice == "4": đọc raw_k = input("Số người: "); nếu không phải số nguyên từ 1 đến 10 thì in Lỗi: Số người phải là số nguyên từ 1 đến 10; ngược lại gọi res = find_block(hall, k) và in Gợi ý: {res[0]} đến {res[1]} hoặc Không còn đủ ghế liền nhau.

Nếu choice == "5": break.

Ngược lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
## 3. Sơ đồ tham chiếu; kiểm chứng bằng is
wrong_hall ──► [ ref_0 , ref_1 ]
                   │       │
                   └───┬───┘
                       ▼
              row_shared: [ ".", ".", "." ]
## 4. Công thức chỉ số và Big-O

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (book)|Thời gian: O(1)Không gian phụ: O(1) |Chuỗi mã ghế ngắn cố định, kiểm tra và gán trực tiếp vào hall[row_idx][col_idx]. |
| Hủy ghế (cancel)|Thời gian: O(1)Không gian phụ: O(1) | Truy cập trực tiếp qua chỉ số hàng/cột và cập nhật ô thành "." trong thời gian hằng số.|
|Đếm ghế trống (free_count) |Thời gian: $O(R \cdot C)$Không gian phụ: $O(1)$ |Duyệt toàn bộ R hàng và C cột (R * C ô) để đếm ".", chỉ dùng một biến đếm. |
|Tìm khối ghế liền nhau (find_block) |Thời gian: $O(R \cdot C)$Không gian phụ: $O(1)$ |Duyệt từng hàng và duyệt mỗi hàng một lượt từ trái sang phải đếm chuỗi "." liên tiếp (tối đa R * C ô), chỉ dùng vài biến đếm. |
