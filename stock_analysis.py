import matplotlib.pyplot as plt
import yfinance as yf
import pandas as pd


# this is the stock we want to analyze
ticker_symbol = [ "NVDA", "AAPL", "VOO"]

# Dictionary that stores each stock's data
stock_data = {}  

# Download approximately one year of daily stock data
for ticker in ticker_symbol:
    data = yf.Ticker(ticker).history(
        period = "1y",
        interval = "1d",
        auto_adjust = True
    )

    # Remove rows where closing price is missing
    data = data.dropna(subset=["Close"])

    # Store the cleaned data in the dictionary
    stock_data[ticker] = data

# check whether data was successfully downloaded
if data.empty:
    print(f"No data found for ticker symbol: {ticker_symbol}")

# Store each stock's total return
returns = {}

for ticker in ticker_symbol:
    data = stock_data[ticker]
    
    # Get the first and last closing prices
    starting_price = data["Close"].iloc[0]
    ending_price = data["Close"].iloc[-1]

    # Calculate the total return
    total_return = (ending_price - starting_price) / starting_price

    # Store the total return in the dictionary
    returns[ticker] = total_return

# Print each stock's return
print ("total returns:")

for ticker, total_return in returns.items():
    print(f"{ticker}: {total_return:.2%}")

# Create a chart showing percentage growth from the same starting value for each stock
plt.figure(figsize=(10, 5))

for ticker in ticker_symbol:
    price = stock_data[ticker]["Close"]

    # Normalize the price data to start at 100
    # this lets us compare performance fairly even when stocks have different prices
    normalized_price = (price / price.iloc[0]) * 100

    plt.plot(normalized_price.index, normalized_price, label=ticker)

plt.title("Stock Performance Comparison")
plt.xlabel("Date")
plt.ylabel("Value of $100 Investment")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show(block = True)