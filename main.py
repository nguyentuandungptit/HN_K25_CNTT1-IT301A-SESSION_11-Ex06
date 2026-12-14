"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import SCREEN_SIZE, add_order, bench_window, finish, make_board

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def show_board(board):
    """In danh sách đơn đang hiển thị và tổng số đơn trên màn hình."""
    for order_code, item_name in board.orders:
        print(f"{order_code} | {item_name}")
    print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")


def handle_add_order(board):
    """Xử lý nhập tên món và thêm đơn mới vào màn hình."""
    item_text = input("Món: ")
    try:
        new_order, dropped_order = add_order(board, item_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm {new_order[0]}: {new_order[1]}.")
    if dropped_order is not None:
        print(f"{dropped_order[0]} rời màn hình.")


def handle_finish_order(board):
    """Xử lý nhập mã đơn đã làm xong để bỏ khỏi màn hình."""
    code_text = input("Mã đơn đã xong: ")
    try:
        done_order = finish(board, code_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã xong {done_order[0]}: {done_order[1]}.")


def handle_benchmark():
    """Chạy đo 3 cách giữ N phần tử gần nhất và in bảng kết quả."""
    rows = bench_window(SIZES)
    print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
    for n, ms_del, ms_slice, ms_deque in rows:
        print(f"{n} | {ms_del:.1f} | {ms_slice:.1f} | {ms_deque:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo màn hình bếp mẫu với 5 đơn ban đầu
    board = make_board()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Dừng an toàn nếu luồng nhập kết thúc đột ngột
            break

        if choice == "1":
            show_board(board)
        elif choice == "2":
            handle_add_order(board)
        elif choice == "3":
            handle_finish_order(board)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
