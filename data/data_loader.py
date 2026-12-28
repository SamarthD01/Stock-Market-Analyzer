import yfinance as yf
import pandas as pd

def load_stock_data(ticker="RELIANCE.NS", period="5y"):
    stock = yf.Ticker(ticker)
    df = stock.history(period=period)
    df.reset_index(inplace=True)

    # Save to data folder
    df.to_csv(f"data/{ticker}_stock.csv", index=False)

    return df