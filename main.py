"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import MAX_MONTHS, money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)
    value = int(text)
    if not low <= value <= high:
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    show_menu()
    principal = None
    rate_bp = None

    while True:
        try:
            choice = read_count("Chọn chức năng (1-5): ", 1, 5, "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            if choice == 1:
                principal = parse_money(input("Nhập số tiền gửi: "))
                rate_bp = parse_rate(input("Nhập lãi suất: "))
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp/100:.2f}%/năm.")
            elif choice == 2:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                months = read_count("Nhập số tháng: ", 1, MAX_MONTHS, "Số tháng phải là số nguyên từ 1 đến 600")
                print(f"Sau {months} tháng: {money(balance_after(principal, rate_bp, months))}")
            elif choice == 3:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                target = parse_money(input("Nhập mục tiêu: "))
                print(f"Cần {months_to_reach(principal, rate_bp, target)} tháng để đạt {money(target)}.")
            elif choice == 4:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                years = read_count("Nhập số năm: ", 1, 50, "Số năm phải từ 1 đến 50")
                table = yearly_table(principal, rate_bp, years)
                for i, bal in enumerate(table, 1):
                    print(f"Năm {i}: {money(bal)}")
            elif choice == 5:
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break
        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
