import logging

logging.basicConfig(
    filename='momo_transactions.log',
    filemode="a",
    level=logging.DEBUG,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%d-%m-%Y %H:%M:%S',
    encoding='utf-8'
)

balance = 0

def loaded_money():
    global balance
    print("NẠP TIỀN VÀO VÍ".center(21,"-"))
    try:
        money = int(input("Nhập số tiền nạp: "))
        if money > 0:
            balance += money
            print(f"Nạp tiền thành công: +{money:,} VND")
            print(f"Số dư hiện tại: {balance:,} VND")
            logging.info(f"Deposit successful: +[{money:,}] VND. Current Balance: [{balance:,}] VND")
            return money
        print("LỖI: Bạn đang nhập số âm")
        logging.error("LỖI: Bạn đang nhập số âm")
    except ValueError:
        print("LỖI: NHẬP SỐ SAI")
        logging.error("LỖI: NHẬP SỐ SAI")
loaded_money()