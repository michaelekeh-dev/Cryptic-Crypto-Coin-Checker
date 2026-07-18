## CRYPTO COIN CHECKER

This is a crypto currency checker I built in python. It pulls live prices from the CoinGecko API and includes a real-time dashboard that updates multiple coins IN PLACE, without constant printing/scrolling.

Built it as a learning project to get more familuar with API requests and visual terminal output.

## Features

- Check the live price of any supported coin
- Live dashboard model: all coins update together in real time
- Graceful handling of API rate limits and bad input 
- Quit cleanly with Ctrl+C

![Crypto price checker dashboard](Images/prcecheckerimg.png)

## Supported coins

Bitcoin, Ethereum, Solana, Litecoin, Dogecoin, Tether, USD Coin, Ripple

## Design decisions

### Why functions and not a class

I built this as plain functions with a single module-level constant (`coins`)
rather than wrapping everything in a class.

The one real issue was duplication where the list of supported coins was repeated
across functions. Instead of reaching for a class, I moved it to a single
constant at the top of the file. If the project grew (per-user watchlists, caching prices between calls), that's
when I'd refactor into a class to hold that state.

## Stuff I learned

**APIs rate limit you.** CoinGecko caps requests on the free tier which is why the dashboard refreshes every 15 seconds rather than constantly, so its not really so useful for taking live trades unless u get a paid one.


**ANSI escape codes.** Moving the cursor and colouring text is just printing specific character sequences. `\033[92m` turns text green, `\033[0m` resets it. You have to clear the line as you go, or leftover characters from a longer previous value stick around.

**Ctrl+C is an exception you can catch.** `KeyboardInterrupt` lets you exit a loop with a proper message instead of dumping a traceback.

## How to run

pip install requests

python main.py

---

Built by [Me](https://github.com/michaelekeh-dev)
