# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem màn hình** | Chọn chức năng `'1'` (`str`) | Danh sách từng đơn theo thứ tự từ cũ đến mới: `<mã> \| <tên món>`, cuối cùng in `Đang hiện <k>/6 đơn` (với `k` từ `0` đến `6`). | - Khi `k < 6` (mặc định ban đầu có `5/6` đơn hoặc sau khi làm xong đơn): hiển thị đúng `k` đơn hiện có và `Đang hiện <k>/6 đơn`.<br>- Khi `k = 0`: chỉ in `Đang hiện 0/6 đơn`. |
| **2. Thêm đơn** | Chọn `'2'` (`str`), nhập tên món `text` (`str`, bỏ khoảng trắng hai đầu, dài `1..40` ký tự) | - Luôn in: `Đã thêm <mã>: <tên món>.` (`JB001`, `JB002`, ...).<br>- Nếu màn hình trước khi thêm đã đủ 6 đơn: in thêm `<mã cũ nhất> rời màn hình.` | - **Bẫy 1 (Đủ 6 đơn):** Chỉ khi màn hình đang có 6/6 đơn mới đẩy đơn cũ nhất (`board.orders[0]`) và in `<mã> rời màn hình.`<br>- **Bẫy 2 (Làm xong rồi thêm):** Nếu trước đó đã bỏ bớt đơn nên màn hình `< 6` đơn, khi thêm mới không có đơn nào bị đẩy ra.<br>- **Bẫy 4 (Nhập sai):** Chuỗi rỗng `""`, toàn khoảng trắng `"   "`, hoặc dài `> 40` ký tự sau khi `strip()` → không tăng bộ đếm `issued`, in `Lỗi: Tên món phải có từ 1 đến 40 ký tự`. |
| **3. Bếp làm xong đơn** | Chọn `'3'` (`str`), nhập mã đơn `text` (`str`, chuẩn hóa `strip().upper()`, cho phép gõ chữ thường như `jb004`) | Xóa đơn khỏi màn hình, nhường chỗ cho đơn mới; in `Đã xong <MÃ>: <tên món>.` | - **Bẫy 4 (Nhập sai / không tồn tại):** Mã đã hoàn thành trước đó, mã không có trên màn hình (ví dụ `jb999`), hoặc chuỗi rỗng → in `Lỗi: Đơn <MÃ> không có trên màn hình` (nếu rỗng thì `<MÃ>` rỗng). |
| **4. Đo ba cách giữ N đơn gần nhất** | Chọn `'4'` (`str`), chạy nội bộ với `sizes = (1000, 2000, 4000)`, `m = 20000` | Bảng 4 cột (`n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)`) với 3 dòng kết quả làm tròn 1 chữ số thập phân. | - **Bẫy 3 (Ít hơn N):** Khi `m < n`, cả 3 hàm `keep_last_del`, `keep_last_slice`, `keep_last_deque` đều giữ đủ cả `m` phần tử và đúng thứ tự chèn vào. |
| **5. Thoát** | Chọn `'5'` (`str`) | In `Bếp đóng ca. Tạm biệt!` và kết thúc vòng lặp chương trình. | Không có bẫy; kết thúc sạch không lỗi. |
| **Nhập menu sai** | Chuỗi khác `'1'..'5'` (ví dụ `'x'`, `''`, `'0'`, `'6'`) | *(Không có trường hợp hợp lệ)* | - **Bẫy 4 (Menu sai):** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính, không dừng chương trình. |

## 2. Luồng chương trình

1. Khởi tạo màn hình bếp mẫu `board = make_board()` gồm 5 đơn (`JB001` đến `JB005`, `issued = 5`, `orders = deque(maxlen=6)`).
2. Bắt đầu vòng lặp vô hạn (`while True`):
   - Gọi `show_menu()` in menu 5 chức năng.
   - Đọc lựa chọn người dùng (bỏ khoảng trắng hai đầu); nếu gặp `EOFError` thì thoát vòng lặp an toàn.
   - Nếu chọn `1`: duyệt từng phần tử `(mã, món)` trong `board.orders` in `<mã> | <món>`, sau đó in `Đang hiện <len(board.orders)>/6 đơn`.
   - Nếu chọn `2`: đọc `text`, gọi `add_order(board, text)` trong khối `try/except ValueError`:
     - Hàm nghiệp vụ `strip()` tên món, kiểm tra `1 <= len <= 40` (sai thì nâng `ValueError`).
     - Tăng `board.issued`, tạo mã `JBxxx`. Kiểm tra trước xem `len(board.orders) == 6` để lưu `dropped = board.orders[0]` (ngược lại `None`), rồi `board.orders.append(new_order)`.
     - Ngoài `main.py`: nếu có `ValueError` thì in `Lỗi: <thông báo>`; ngược lại in `Đã thêm ...` và nếu `dropped` khác `None` thì in `<mã> rời màn hình.`
   - Nếu chọn `3`: đọc `text`, gọi `finish(board, text)` trong khối `try/except ValueError`:
     - Hàm nghiệp vụ chuẩn hóa `text.strip().upper()`, tìm đơn có mã trùng trong `board.orders`; nếu thấy thì gọi `board.orders.remove(order)` và trả về `order`, không thấy thì nâng `ValueError`.
     - Ngoài `main.py`: nếu có `ValueError` thì in `Lỗi: <thông báo>`; ngược lại in `Đã xong <mã>: <món>.`
   - Nếu chọn `4`: gọi `bench_window((1000, 2000, 4000))` và in tiêu đề + từng dòng số đo `ms`.
   - Nếu chọn `5`: in `Bếp đóng ca. Tạm biệt!` và `break`.
   - Các lựa chọn khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| `del items[0]` | $O(1)$ khi chưa đầy; $O(N)$ khi đã đủ $N$ phần tử (phải dịch trái $N - 1$ phần tử) | $O(m \cdot N)$ (cụ thể với $m > N$ là $O((m - N) \cdot N)$; nếu $m \le N$ là $O(m)$) |
| cắt lát (`items[-N:]`) | $O(N)$ ở mỗi lần thêm khi danh sách đạt cỡ $N$ (cấp phát list mới và sao chép tối đa $N$ phần tử) | $O(m \cdot N)$ |
| `deque(maxlen)` | $O(1)$ (thêm cuối và tự đẩy phần tử đầu trong cấu trúc block liên kết hai đầu) | $O(m)$ (không phụ thuộc $N$) |

Phiên bản Python, máy đo: Python 3.14.10, Linux x86_64, CPU AMD Ryzen 5 7520U with Radeon Graphics (8 CPUs), `m = 20.000` phần tử.

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 2.4 | 30.2 | 0.7 |
| 2.000 | 3.4 | 56.7 | 0.8 |
| 4.000 | 6.9 | 107.1 | 0.8 |

**Nhận xét mức tăng khi N gấp đôi:**
- **`del items[0]`:** Từ `1.000 → 2.000` tăng `1.42` lần (`2.4 → 3.4` ms); từ `2.000 → 4.000` tăng `2.03` lần (`3.4 → 6.9` ms). Độ phức tạp tiệm cận tuyến tính theo $N$ (ở $N = 1.000$ chi phí vòng lặp Python còn chiếm tỷ trọng đáng kể nên hệ số nhỏ hơn 2, lên $N = 2.000 \to 4.000$ đạt đúng ~2 lần).
- **Cắt lát (`items[-n:]`):** Từ `1.000 → 2.000` tăng `1.88` lần (`30.2 → 56.7` ms); từ `2.000 → 4.000` tăng `1.89` lần (`56.7 → 107.1` ms), chậm hơn `deque` từ **~43 lần** ($N=1.000$) đến **~134 lần** ($N=4.000$) do phải liên tục tạo list mới và sao chép lại toàn bộ cửa sổ $N$ phần tử.
- **`deque(maxlen=N)`:** Từ `1.000 → 2.000` tăng `1.14` lần (`0.7 → 0.8` ms); từ `2.000 → 4.000` giữ nguyên `1.00` lần (`0.8 → 0.8` ms). Thời gian gần như bất biến khi $N$ tăng, phản ánh đúng độ phức tạp $O(1)$ cho mỗi lần thêm.

## 4. finish và kết luận

- **Vì sao `finish` dùng `remove` trên `deque` vẫn chấp nhận được với màn hình 6 đơn:**
  Thao tác `deque.remove(order)` duyệt tuần tự từ đầu hàng đợi để tìm đúng phần tử rồi xóa, có độ phức tạp $O(k)$ với $k$ là số đơn hiện có trên màn hình. Tuy nhiên màn hình bếp Jollibee bị giới hạn cứng `SCREEN_SIZE = 6`, nên $k \le 6$ là một hằng số rất nhỏ ($O(1)$ trên thực tế). Việc duyệt tối đa 6 phần tử chỉ mất vài trăm nano giây, giúp code đơn giản, giữ nguyên thứ tự FIFO của các đơn còn lại mà không cần duy trì thêm cấu trúc ánh xạ phụ.
- **Nếu $N$ là 100.000 thì sao:**
  Nếu mở rộng bài toán lên $N = 100.000$ phần tử và thường xuyên xóa phần tử bất kỳ theo mã đơn, `deque.remove` sẽ phải duyệt trung bình $N / 2 = 50.000$ phần tử rồi dịch chuyển bộ nhớ trong block của `deque` ở mỗi lần xóa ($O(N)$), gây nghẽn hiệu năng đáng kể. Khi đó cần kết hợp bảng băm (`dict`) để tra cứu theo mã trong $O(1)$ cùng với `collections.OrderedDict` (`pop(key)` trong $O(1)$) hoặc danh sách liên kết đôi tự quản lý (hoặc đánh dấu xóa lười / lazy deletion).
- **Kết luận cho Jollibee:**
  1. **Tại màn hình bếp (6 đơn):** `collections.deque(maxlen=6)` kết hợp `remove` cho chức năng hoàn thành đơn là lựa chọn tối ưu: gọn nhẹ, tự động đẩy đơn cũ nhất khi màn hình đầy và hiệu năng dư sức đáp ứng thời gian thực.
  2. **Tại hệ thống báo cáo ($N$ hàng nghìn sự kiện gần nhất):** Nên thay thế hoàn toàn hai cách dùng `list` (`del items[0]` và cắt lát) bằng `deque(maxlen=N)` để đạt tốc độ $O(1)$ ổn định bất kể $N$ tăng lớn. Nếu hệ thống báo cáo có thêm nhu cầu xóa/cập nhật sự kiện bất kỳ theo ID ở quy mô $N = 100.000$, nên dùng `OrderedDict` kết hợp kiểm soát kích thước `maxlen`.
