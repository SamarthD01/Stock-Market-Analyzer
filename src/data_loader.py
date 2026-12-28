import yfinance as yf


def load_stock_data(ticker="TCS.NS", period="5y"):
    history = yf.Ticker(ticker).history(period=period, auto_adjust=True)
    if history is None or history.empty:
        return None
    history = history.reset_index()
    # yfinance may return either Date or Datetime depending on the interval/version.
    date_column = "Date" if "Date" in history.columns else "Datetime"
    history = history.rename(columns={date_column: "Date"})
    history["Date"] = __import__("pandas").to_datetime(history["Date"]).dt.tz_localize(None)
    return history
