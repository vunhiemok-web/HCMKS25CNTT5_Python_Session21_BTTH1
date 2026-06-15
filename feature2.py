import logging

logging.basicConfig(
    filename='momo_transactions.log',
    filemode="a",
    level=logging.DEBUG,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%d-%m-%Y %H:%M:%S',
    encoding='utf-8'
)

balance = 100000000

def transfer_money(balance):
    phone_num = input("Nhập số điện thoại cần chuyển: ")
    if not phone_num.isdigit() or not phone_num.startswith("0") or not len(phone_num) == 10:
        print("Bạn nhập số điện thoại không tồn tại")
        logging.error("Nhập sai định dạng số")
    else:
        while True:
            try:
                num_money = int(input("Nhập số tiền cần chuyển: "))
                if num_money < 0:
                    print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                    logging.error(
                        f"InvalidAmountError: Attempted to process {num_money} VND.")
                elif num_money > balance:
                    print("Giao dịch thất bại: Số dư của bạn không đủ.")
                    logging.error(
                        f"InsufficientBalanceError: Attempted to transfer {num_money:,} VND with balance {balance:,} VND.")
                else:
                    print(f"Chuyển tiền Chuyển tiền thành công tới số điện thoại {phone_num}.")
                    print(f"Số tiền đã chuyển: {num_money:,} VND")
                    balance -= num_money
                    print(f"Số dư còn lại: {balance:,} VND")
                    logging.info(
                        f"Transfer successful: -{num_money:,} VND to 0987654321. Current Balance: {balance:,}")
                    if num_money > 10000000:
                        logging.warning(
                            f"High value transaction detected: {num_money:,} VND to {phone_num}")
                    break

            except ValueError:
                print("Nhập số nguyên dương")
                logging.error("Lỗi định dạng số")
transfer_money(balance)