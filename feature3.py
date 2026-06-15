import logging

logging.basicConfig(
    filename='momo_transactions.log',
    filemode="a",
    level=logging.DEBUG,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%d-%m-%Y %H:%M:%S',
    encoding='utf-8'
)

balance = 1000000000

def account_balance(balance):
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {balance}")
    
account_balance(balance)