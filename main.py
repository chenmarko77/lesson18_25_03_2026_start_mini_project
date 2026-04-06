import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(funcName)s | %(message)s',
    handlers=[
        logging.FileHandler("project_logger.log", mode="w", encoding="utf-8"),
    ]
)

currency_rate = {
    "UAH": 1,
    "USD": 43.5,
    "EUR": 50.4,
}



wallets = {
    "marko": {"UAH": 100, "USD": 20, "EUR": 30},
    "petro": {"UAH": 150, "USD": 40, "EUR": 10},
    "denis": {"UAH": 300, "USD": 10, "EUR": 80}
}

template = {"UAH": 0, "USD": 0, "EUR": 0}

from datetime import datetime
transactions = []


def log_transaction(tx_type, wallet, currency, amount, target=None):
    transaction = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": tx_type,
        "wallet": wallet,
        "currency": currency,
        "amount": amount,
        "target": target
    }
    transactions.append(transaction)
    print(transactions)

def show_currency():
    print(currency_rate)


def add_currency():
    name = input("enter new currency name: ").strip().upper()

    logging.info(f"Спроба додати валюту: {name}")

    if name in currency_rate:
        print("currency already exists")
        logging.warning(f"Валюта вже існує: {name}")
        return

    rate = float(input("enter rate: ").strip())
    currency_rate[name] = rate

    logging.info(f"Валюта {name} додана з курсом {rate}")

def delete_currency():
    name = input("enter currency to delete: ").strip().upper()
    if name in currency_rate:
        del currency_rate[name]
        print("deleted")
    else:
        print("not found")


def update_currency():
    name = input("enter currency: ").strip().upper()
    if name not in currency_rate:
        print("not found")
        return

    rate = float(input("enter new rate: ").strip())
    currency_rate[name] = rate


def clear_currency():
    currency_rate.clear()
    print("all rates deleted")




def create_wallet():
    name = input("enter wallet name: ").strip()
    wallets[name] = template.copy()


def add_money():
    name = input("wallet name: ").strip()
    if name not in wallets:
        print("wallet not found")
        return

    curr = input("currency: ").strip().upper()
    if curr not in currency_rate:
        print("currency not supported")
        return

    amount = float(input("amount: "))
    wallets[name][curr] = wallets[name].get(curr, 0) + amount


def withdraw_money():
    name = input("wallet name: ").strip()
    if name not in wallets:
        print("wallet not found")
        return

    curr = input("currency: ").strip().upper()
    amount = float(input("amount: "))

    if wallets[name].get(curr, 0) >= amount:
        wallets[name][curr] -= amount
        print("success")

        log_transaction("withdraw", name, curr, amount)
    else:
        print("not enough money")


def transfer_money():
    sender = input("from: ").strip()
    receiver = input("to: ").strip()

    if sender not in wallets or receiver not in wallets:
        print("wallet not found")
        return

    curr = input("currency: ").strip().upper()
    amount = float(input("amount: "))

    if wallets[sender].get(curr, 0) >= amount:
        wallets[sender][curr] -= amount
        wallets[receiver][curr] = wallets[receiver].get(curr, 0) + amount

        print("transfer successful")

        # дві транзакції
        log_transaction("transfer_out", sender, curr, amount, receiver)
        log_transaction("transfer_in", receiver, curr, amount, sender)
    else:
        print("not enough money")


def show_wallets():
    print(wallets)


def delete_wallet():
    name = input("wallet name: ").strip()
    if name in wallets:
        wallets.pop(name)
        print("deleted")
    else:
        print("not found")



def show_menu():
    print("\n1 курси")
    print("2 додати валюту")
    print("3 видалити валюту")
    print("4 змінити курс")
    print("5 очистити курси")
    print("6 створити гаманець")
    print("7 додати гроші")
    print("8 зняти гроші")
    print("9 переказ")
    print("10 показати гаманці")
    print("11 видалити гаманець")


def main():
    logging.info("Програма стартувала")

    while True:
        show_menu()
        choice = input("choice: ").strip()
        logging.info(f"choice: {choice}")

        if choice == "1":
            show_currency()
        elif choice == "2":
            add_currency()
        elif choice == "3":
            delete_currency()
        elif choice == "4":
            update_currency()
        elif choice == "5":
            clear_currency()
        elif choice == "6":
            create_wallet()
        elif choice == "7":
            add_money()
        elif choice == "8":
            withdraw_money()
        elif choice == "9":
            transfer_money()
        elif choice == "10":
            show_wallets()
        elif choice == "11":
            delete_wallet()
        else:
            print("invalid choice")


if __name__ == "__main__":
    main()

    