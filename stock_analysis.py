import matplotlib.pyplot as plt
import yfinance as yf

# this is the stock we want to analyze
ticker_symbol = "NVDA"

# Download approximately one year of daily stock data
stock_data = yf.Ticker(ticker_symbol).history(
    period = "1y",
    interval = "1d",
    auto_adjust = True
 )

# check whether data was successfully downloaded
if stock_data.empty:
    print(f"No data found for ticker symbol: {ticker_symbol}")
else:
    # display the first five rows of the downloaded data
    print("First five rows of the data:")
    print(stock_data.head())

    # display the names of the available columns.
    print("\nAvailable columns in the data:")
    print(stock_data.columns)

    # remove any rows with missing values
    stock_data.dropna(inplace=True)

    # Get the first and last closing prices
    starting_price = stock_data["Close"].iloc[0]
    ending_price = stock_data["Close"].iloc[-1]

    # calculate the total return
    total_return = (ending_price - starting_price) / starting_price

    # Display the results
    print(f"\nTicker: {ticker_symbol}")
    print(f"Starting Price: ${starting_price:.2f}")
    print(f"Ending Price: ${ending_price:.2f}")
    print(f"Total Return over the period: {total_return:.2%}")

    # Create a price chart
    plt.figure(figsize=(10, 5))
    plt.plot(stock_data.index, stock_data['Close'])

    # Add labels and formatting
    plt.title(f"{ticker_symbol} Adjusted closing price")
    plt.xlabel("Date")
    plt.ylabel("Price in Dollars")
    plt.grid(True)
    plt.tight_layout()

    plt.show(block=True)