import yfinance as yf
import pandas as pd

def load_stock_data(ticker="TCS.NS", period="5y"):
    stock = yf.Ticker(ticker)          # Connect to Yahoo Finance
    df = stock.history(period=period)  # Download data
    df.reset_index(inplace=True)       # Make Date a column
    return df

if __name__ == "__main__":
    df = load_stock_data()
    print(df.head())