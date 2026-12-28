import matplotlib.pyplot as plt

def plot_stock(df):
    plt.figure(figsize=(12,6))
    plt.plot(df["Date"], df["Close"], label="Close Price")
    plt.plot(df["Date"], df["MA50"], label="50-Day MA")
    plt.plot(df["Date"], df["MA200"], label="200-Day MA")
    plt.legend()
    plt.title("Stock Price Analysis")
    plt.show()