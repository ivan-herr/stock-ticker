# Uses yfinance API to fetch real-time data.
# Program will not function if API is not imported.
import yfinance as yf
import time
from datetime import datetime


def get_stock_price(symbol):
    """
    Uses the yfinance module to scrape the last stock price for a given stock symbol.
    :param symbol: The stock symbol to scrape. (e.g. AAPL)
    :return: Returns the last price of the stock symbol.
    """
    try:
        stock = yf.Ticker(symbol)

        price = stock.fast_info['last_price']

        return price

    except Exception as e:
        print(f"Error: Failed to fetch stock price for {symbol}: {e}")
        return None


# --- Main Code ---

# --- Portfolio ---
# Program will scrape for live stock prices of Apple, AMD, Nvidia, and Volkswagen Group, respectively.
my_portfolio = ['AAPL', 'AMD', 'NVDA', 'VWAGY']

print("Live Yahoo Finance stock price monitor (Ctrl+C to stop): ")

# --- Continuous Stock Price Loop ---
# The loop will continue to loop until the user decides to terminate it.
# Returns prices from the portfolio symbols are updated every 10 seconds.
# Returns error if unable to scrape price for symbol.
try:
    while True:
        now = datetime.now().strftime('%H:%M:%S')
        print(f"\n[{now}] Update:")

        for stock in my_portfolio:
            price = get_stock_price(stock)
            if price:
                print(f"\t{stock:<6}: ${price:,.2f}")
            else:
                print(f"\t{stock:<6}: Error fetching stock price.")

        # Line to divide the sets of stock prices.
        print("-" * 30)
        time.sleep(10)

except KeyboardInterrupt:
    print("\nTicker stopped by user. Goodbye!")