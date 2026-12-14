"""Nghiệp vụ màn hình bếp của nhà hàng Jollibee: chỉ hiện N đơn gần nhất.

Màn hình giữ đơn trong deque(maxlen=SCREEN_SIZE): thêm đơn mới khi đã đủ thì đơn cũ nhất tự rời màn hình.
Đơn là tuple (mã, món). Hàm đo so sánh ba cách giữ N phần tử gần nhất.
"""
import timeit
from collections import deque

SCREEN_SIZE = 6


class Board:
    """Có sẵn. Màn hình bếp: orders là deque(maxlen=SCREEN_SIZE), issued là số đơn đã cấp mã."""

    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def add_order(board, text):
    """Thêm đơn mới (món 1 đến 40 ký tự, bỏ khoảng trắng hai đầu; sai báo ValueError("Tên món phải có từ 1 đến 40 ký tự")).
    Mã "JB" + 3 chữ số. Trả về (đơn mới, đơn bị đẩy khỏi màn hình hoặc None)."""
    # Chuẩn hóa tên món trước khi kiểm tra độ dài để loại bỏ chuỗi toàn khoảng trắng
    item_name = text.strip()
    if not (1 <= len(item_name) <= 40):
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    # Chỉ cấp mã mới khi tên món hợp lệ
    board.issued += 1
    order_code = f"JB{board.issued:03d}"
    new_order = (order_code, item_name)

    # Nếu màn hình đã đủ 6 đơn, đơn cũ nhất ở đầu deque sẽ bị đẩy ra khi thêm mới
    dropped_order = board.orders[0] if len(board.orders) == board.orders.maxlen else None
    board.orders.append(new_order)
    return new_order, dropped_order


def make_board():
    """Có sẵn. Màn hình mẫu 5 đơn."""
    board = Board()
    for item in ["Gà giòn 2 miếng", "Mì Ý sốt bò", "Burger tôm", "Gà giòn 1 miếng", "Kem sundae"]:
        add_order(board, item)
    return board


def finish(board, text):
    """Bếp làm xong đơn có mã text (viết hoa, bỏ khoảng trắng): bỏ khỏi màn hình, trả về đơn.
    Không có trên màn hình báo ValueError("Đơn <mã> không có trên màn hình")."""
    # Chuẩn hóa mã đơn: bỏ khoảng trắng hai đầu và chuyển sang chữ hoa
    target_code = text.strip().upper()
    for order in board.orders:
        if order[0] == target_code:
            board.orders.remove(order)
            return order
    raise ValueError(f"Đơn {target_code} không có trên màn hình")


def keep_last_del(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, đủ n thì del items[0]."""
    items = []
    for k in range(m):
        if len(items) == n:
            del items[0]
        items.append(k)
    return items


def keep_last_slice(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, mỗi lần cắt lấy n phần tử cuối."""
    items = []
    for k in range(m):
        items.append(k)
        items = items[-n:]
    return items


def keep_last_deque(n, m):
    """Giữ n phần tử gần nhất bằng deque(maxlen=n): thêm m số. Trả về deque."""
    # Dùng deque(maxlen=n) để tự động loại bỏ phần tử cũ nhất khi vượt quá n
    items = deque(maxlen=n)
    for k in range(m):
        items.append(k)
    return items


def bench_window(sizes, m=20000):
    """Với từng n: đo (ms) ba hàm keep_last_* với cùng n, m. Trả về list bộ (n, ms del, ms cắt lát, ms deque)."""
    best = {n: [float("inf"), float("inf"), float("inf")] for n in sizes}
    funcs = (keep_last_del, keep_last_slice, keep_last_deque)
    # Đo xen kẽ nhiều vòng để mọi kích thước n đều có mẫu ở trạng thái xung nhịp ổn định
    for _ in range(6):
        for n in sizes:
            for idx, func in enumerate(funcs):
                elapsed_ms = timeit.timeit(lambda fn=func, size=n: fn(size, m), number=1) * 1000
                if elapsed_ms < best[n][idx]:
                    best[n][idx] = elapsed_ms
    return [(n, best[n][0], best[n][1], best[n][2]) for n in sizes]
