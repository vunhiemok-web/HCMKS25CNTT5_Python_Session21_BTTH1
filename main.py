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

def account_balance(balance):
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {balance}")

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
        
        logging.error("LỖI: Bạn đang nhập số âm")
    except ValueError:
        logging.error("LỖI: NHẬP SỐ SAI")
        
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

def main():
    while True:
        print("========== VÍ MOMO GIẢ LẬP ==========".center(50,"="))
        print("""
1. Nạp tiền vào ví

2. Chuyển tiền

3.  Xem số dư hiện tại

4. Thoát chương trình 

===============================================""")
        while True:
            try:
                choice = int(input("Chọn chức năng (1-4): "))
                
                if 1 <= choice <= 4:
                    break
                logging.ERROR("Người dùng nhập lỗi")
                print("Vui lòng chỉ chọn 1 - 4")
            except ValueError:
                print("Chỉ nhập lựa chọn từ 1 - 4")
        match choice:
            case 1:
                loaded_money()
            case 2:
                transfer_money(balance)
            case 3:
                account_balance(balance)   
            case 4:
                print("Thoát chương trình!") 
                logging.info("System shutdown")  
                break
    
if __name__ == "__main__":
    main()