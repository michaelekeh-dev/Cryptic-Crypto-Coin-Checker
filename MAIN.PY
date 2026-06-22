import requests
import time

coins = ["bitcoin", "ethereum", "solana", "litecoin", "dogecoin", "tether", "usd-coin", "ripple"]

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
    req = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd")
    data = req.json()

    price = data[coin]["usd"]
    return f"The current price of {coin} : {price}"

def show_coins():
    print("\nSupported coins:")
    for coin in coins:
        print(f"  • {coin.capitalize()}")

def live_price():
    coin_ids = ",".join(coins)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_ids}&vs_currencies=usd&include_24hr_change=true"

    print("\n" + "═" * 30)
    print("     LIVE CRYPTO PRICES")
    print("  updates every 15s · Ctrl+C to stop")
    print("═" * 30)

    try:
        while True:
            data = requests.get(url).json()
            for coin in coins:
                price = data[coin]["usd"]
                change = data[coin]["usd_24h_change"]
                color = "\033[92m" if change >= 0 else "\033[91m"
                reset = "\033[0m"
                print(f"  {coin.capitalize():<10} ${price:>12,.2f}   {color}{change:>+6.2f}%{reset}\033[K")
            time.sleep(15)
            print(f"\033[{len(coins)}A", end="")  
    except KeyboardInterrupt:
        print("\nOperation Stopped...")
        time.sleep(1)
    
def main():
    while True:
        print(f"\n\n🪙🪙   WELCOME TO THE CRYPTIC COIN CHECKER!  🪙🪙\n\n-------------------------------------")
        print(f"1. Check our amazing category of our finest crypto coins")
        print(f"2. Check the price of any coin!")
        print(f"3. Check all of our coins LIVE simultaneously")
        print(f"4. Quit")
        coin = input("Enter your coin: ").strip().lower()
        choice = input("Select one of the Options: ")
        if choice == "1":
            show_coins()
        elif choice == "2":
            print(retrive_btc_price(coin))
        elif choice == "3":
            live_price()
        elif choice == "4":
            break
        else:
            print("Invalid Option please pick options 1-4")
        #Dont mind the cool loading screen ;)
        print("Returning Back to Homescreen...")
        time.sleep(1)
        for filled in range(1, 16):
            print(f"\r{'█' * filled:<15}", end="", flush=True)
            time.sleep(0.1)    

main()