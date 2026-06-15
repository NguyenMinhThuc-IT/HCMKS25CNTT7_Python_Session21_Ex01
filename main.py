import logging

# Cấu hình hệ thống logging tập trung theo chuẩn format yêu cầu
logging.basicConfig(
    filename="momo_transactions.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


def menu():
    """Hiển thị Menu giao diện CLI."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")


def deposit(user_money):
    """Xử lý nạp tiền, bắt buộc nhập lại nếu dữ liệu sai."""
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount_input = input("Nhập số tiền cần nạp: ").strip()
            input_money = int(amount_input)

            if input_money <= 0:
                logging.error(
                    f"InvalidAmountError: Attempted to process "
                    f"{input_money} VND."
                )
                print(f"\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
                continue  # Bắt nhập lại tiền

            # Nạp tiền thành công
            user_money += input_money
            print(f"\nNạp tiền thành công: +{input_money:,} VND")
            print(f"Số dư hiện tại: {user_money:,} VND")

            logging.info(
                f"Deposit successful: +{input_money} VND. "
                f"Current Balance: {user_money}"
            )
            break  # Thành công -> Thoát vòng lặp để về Menu

        except ValueError:
            # Bắt đúng lỗi khi người dùng nhập chữ và ghi log chuẩn format
            logging.error("ValueError: Invalid numeric input for deposit.")
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")

    return user_money


def transfer(user_money):
    """Xử lý chuyển tiền, nhập sai bước nào bắt gõ lại bước đó."""
    print("\n--- CHUYỂN TIỀN ---")
    
    # Vòng lặp 1: Ép nhập số điện thoại hợp lệ
    while True:
        phone_number = input("Nhập số điện thoại người nhận: ").strip()
        if phone_number.isdigit() and len(phone_number) == 10:
            break
        print("Lỗi: Số điện thoại không hợp lệ (Phải đúng 10 số).")

    # Vòng lặp 2: Ép nhập số tiền hợp lệ và kiểm tra tài sản
    while True:
        try:
            amount_input = input("Nhập số tiền cần chuyển: ").strip()
            payment = int(amount_input)

            if payment <= 0:
                logging.error(
                    f"InvalidAmountError: Attempted to process "
                    f"{payment} VND."
                )
                print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
                continue

            if payment > user_money:
                logging.error(
                    f"InsufficientBalanceError: Attempted to transfer "
                    f"{payment} VND with balance {user_money} VND."
                )
                print(f"\nGiao dịch thất bại: Số dư của bạn không đủ.")
                print(f"Số dư hiện tại: {user_money:,} VND")
                continue

            # Cảnh báo giao dịch lớn nhưng vẫn tiếp tục xử lý
            if payment >= 10000000:
                logging.warning(
                    f"High value transaction detected: {payment} "
                    f"VND to {phone_number}"
                )

            # Chuyển tiền thành công
            user_money -= payment
            print(f"\nChuyển tiền thành công tới số điện thoại {phone_number}.")
            print(f"Số tiền đã chuyển: {payment:,} VND")
            print(f"Số dư còn lại: {user_money:,} VND")

            logging.info(
                f"Transfer successful: -{payment} VND to {phone_number}. "
                f"Current Balance: {user_money}"
            )
            break  # Hoàn tất giao dịch -> Về Menu

        except ValueError:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")

    return user_money


def check_balance(user_money):
    """Hiển thị số dư hiện tại và ghi log kiểm toán."""
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {user_money:,} VND")
    logging.info(f"Balance checked. Current Balance: {user_money}")


def main():
    user_money = 0

    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                user_money = deposit(user_money)
            case "2":
                user_money = transfer(user_money)
            case "3":
                check_balance(user_money)
            case "4":
                print("\nCảm ơn bạn đã sử dụng dịch vụ.")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 4.")


if __name__ == "__main__":
    main()