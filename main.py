"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Lựa chọn: ").strip()
        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for code, name, original, promo in promo_prices(shop):
                print(f"{code} | {name} | {money(original)} -> {money(promo)}")
        elif choice == "2":
            try:
                formula = set_formula(shop, input("Công thức: "))
                print(f"Đã áp dụng: {formula}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            solution = input("Giải pháp (1 hoặc 2): ").strip()
            if solution not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            formula = input("Công thức: ")
            try:
                price = int(input("Giá: ").strip())
                evaluator = eval_v1 if solution == "1" else eval_v2
                print(f"Kết quả: {money(evaluator(formula, price))}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("Đo so sánh hai giải pháp:")
            for n, ms_v1, ms_v2 in benchmark(SIZES):
                print(f"{n}: giải pháp 1 {ms_v1:.3f}ms, giải pháp 2 {ms_v2:.3f}ms")
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
