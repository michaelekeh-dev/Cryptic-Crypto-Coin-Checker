import requests
import time

coins = ["bitcoin", "ethereum", "solana", "litecoin", "dogecoin", "tether", "usd-coin", "ripple"]

# Supported currencies and their display symbols.
# "usd" is the default — current_currency gets changed via the menu, never hardcoded elsewhere.
symbols = {"usd": "$", "gbp": "£", "eur": "€"}
current_currency = "usd"


def check_category(coin):
    if coin in coins:
        return f"{coin} is in our category!"
    else:
        return f"{coin} is not in our category!"


def retrive_btc_price(coin):
    if coin in coins:
        pass
    else:
        return f"The coin u have selected is not in our category"
    req = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies={current_currency}")
    data = req.json()

    price = data[coin][current_currency]
    symbol = symbols[current_currency]
    return f"The current price of {coin} : {symbol}{price}"


def show_coins():
    print("\nSupported coins:")
    for coin in coins:
        print(f"  • {coin.capitalize()}")


def change_currency():
    print("\nSupported currencies:")
    for code in symbols:
        print(f"  • {code.upper()} ({symbols[code]})")

    choice = input("Enter currency code: ").strip().lower()
    if choice in symbols:
        print(f"Currency set to {choice.upper()} ({symbols[choice]})")
        return choice
    else:
        print("That's not a supported currency, no changes made.")
        return current_currency


def live_price():
    coin_ids = ",".join(coins)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_ids}&vs_currencies={current_currency}&include_24hr_change=true"
    symbol = symbols[current_currency]
    change_key = f"{current_currency}_24h_change"

    print("\n" + "═" * 30)
    print("     LIVE CRYPTO PRICES")
    print("  updates every 15s · Ctrl+C to stop")
    print("═" * 30)

    try:
        while True:
            data = requests.get(url).json()
            for coin in coins:
                price = data[coin][current_currency]
                change = data[coin][change_key]
                color = "\033[92m" if change >= 0 else "\033[91m"
                reset = "\033[0m"
                print(f"  {coin.capitalize():<10} {symbol}{price:>12,.2f}   {color}{change:>+6.2f}%{reset}\033[K")
            time.sleep(15)
            print(f"\033[{len(coins)}A", end="")
    except KeyboardInterrupt:
        print("\nOperation Stopped...")
        time.sleep(1)


def main():
    global current_currency
    while True:
        print(f"\n\n🪙🪙   WELCOME TO THE CRYPTIC COIN CHECKER!  🪙🪙\n\n-------------------------------------")
        print(f"1. Check our amazing category of our finest crypto coins")
        print(f"2. Check the price of any coin!")
        print(f"3. Check all of our coins LIVE simultaneously")
        print(f"4. Change currency (current: {current_currency.upper()})")
        print(f"5. Quit")
        coin = input("Enter your coin: ").strip().lower()
        choice = input("Select one of the Options: ")
        if choice == "1":
            show_coins()
        elif choice == "2":
            print(retrive_btc_price(coin))
        elif choice == "3":
            live_price()
        elif choice == "4":
            current_currency = change_currency()
        elif choice == "5":
            break
        else:
            print("Invalid Option please pick options 1-5")
        #Dont mind the cool loading screen ;)
        print("Returning Back to Homescreen...")
        time.sleep(1)
        for filled in range(1, 16):
            print(f"\r{'█' * filled:<15}", end="", flush=True)
            time.sleep(0.1)

main()