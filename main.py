currency_rate = {
    "UAH": "1",
    "USD": "43.5",
    "EUR": "50.4",
}
wallets = {
    "marko": {"UAH": 100, "USD": 20, "EUR": 30,}, 
    "petro": {"UAH": 150, "USD": 40, "EUR": 10,},  
    "denis": {"UAH": 300, "USD": 10, "EUR": 80,}
    
    }
template = {"UAH": 0, "USD": 0, "EUR": 0,}

while True:
    print("1 дізнатись курси валюти: ")
    print("2 додати валюту: ")
    print("3 видалити валюту з курсів: ")
    print("4 Змінити курс валют: ")
    print("5 очистити курси валют: ")


    print('6 створити гаманець: ')
    print("7 додати валюту в гаманець: ")
    print("8 Зняти з гаманця гроші: ")
    print("9 Переказати з гаманця гроші на інший гаманець.")
    print("10 показати всі гаманці: ")
    print("11 Видалити гаманець: ")
    
    choice = input("enter choice:").strip()
 
    if choice == "1":
        print(currency_rate)
    elif choice == "2":
        new_curr_name = input("enter new currency name:").strip().upper()
        if new_curr_name in currency_rate:
            print("currency already exist")
        else:
            new_curr_rate = input("enter new currency rate:").strip()
            currency_rate[new_curr_name] = new_curr_rate
    elif choice == "3":
        del_curr_name = input("enter currency name to delete:").strip().upper()
        if del_curr_name in currency_rate:
            del currency_rate[del_curr_name]
            print(f"currency {del_curr_name} deleted")
        else:
            print(f"currency {del_curr_name} not found")


    elif choice == "4":
        curr_name = input("enter currency name: ").strip().upper()
        if curr_name in currency_rate:
            new_rate = input("enter new currency rate: ").strip()
            currency_rate[curr_name] = new_rate
            print(f"currency {curr_name} rate updated to {new_rate}")
        else:
            print(f"currency {curr_name} not found")     

    elif choice == "5":
        currency_rate.clear()
        print("currency rate cleared")

    elif choice == "6":
        new_wallet_name = input("enter new wallet name:").strip()
        wallets[new_wallet_name] = template

    elif choice == "7":
        wallet_name = input("enter wallet name:").strip()
        if wallet_name in wallets:
            curr_name = input("enter currency name:").strip().upper()
            if curr_name in currency_rate:
               amount = input("Enter amount:").strip()
            if curr_name in wallets[wallet_name]:
               wallets[wallet_name][curr_name] += float(amount)
            else:
               wallets[wallet_name][curr_name] = float(amount)
               print("added")
        else:
            print("currency not found")

    elif choice == "8":
        wallet_name = input("enter wallet name:").strip()
        if wallet_name in wallets:
            curr_name = input("enter currency name:").strip().upper()
            if curr_name in currency_rate:
               amount = float(input("Enter amount:").strip())
            if curr_name in wallets[wallet_name]:
                if wallets[wallet_name][curr_name] >= amount:                  
                    wallets[wallet_name][curr_name] -= float(amount)
                    print("withdraw successful")
                else:
                    print("not enough money")
            else:
                print("currency not in wallet")
        else:
            print("currency not supported")

    elif choice == "9":
        wallet_from = input("enter wallet name to send from: ").strip()
        wallet_to = input("enter wallet name to send to: ").strip()

        if wallet_from in wallets and wallet_to in wallets:
            curr_name = input("enter currency name: ").strip().upper()

            if curr_name in wallets[wallet_from] and curr_name in wallets[wallet_to]:
                amount = float(input("enter amount to send: ").strip())

                if wallets[wallet_from][curr_name] >= amount:
                    wallets[wallet_from][curr_name] -= amount
                    wallets[wallet_to][curr_name] += amount

                    print(f"{amount} {curr_name} sent from {wallet_from} to {wallet_to}")
                else:
                    print("not enough money")
            else:
                print(f"{curr_name} does not exist in one of the wallets")
        else:
            print(f"{wallet_from} or {wallet_to} does not exist in wallets {list(wallets.keys())}")
    elif choice == "10":
        print(wallets)

    elif choice == "11":
        wallet_name = input("enter wallet name:").strip()
        if wallet_name in wallets:
            removed_name = wallets.pop(wallet_name)
            print(f"this wallet was removed: {removed_name}")
        else:
            print(f"{wallet_name} was not found in wallets {list(wallets.keys())}.")