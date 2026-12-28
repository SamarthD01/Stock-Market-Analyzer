import numpy as np
import pandas as pd


def forecast_price(df, periods=30):
    """Return a simple least-squares price trend for illustration, not prediction."""
    history = df[["Date", "Close"]].dropna().tail(180).copy()
    if len(history) < 10:
        raise ValueError("At least 10 valid closing prices are needed for the exploratory trend.")
    x = np.arange(len(history), dtype=float)
    y = history["Close"].to_numpy(dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    residuals = y - (slope * x + intercept)
    spread = float(np.std(residuals, ddof=2)) if len(residuals) > 2 else 0.0
    future_x = np.arange(len(history), len(history) + periods, dtype=float)
    projected = slope * future_x + intercept
    dates = pd.bdate_range(start=history["Date"].iloc[-1] + pd.Timedelta(days=1), periods=periods)
    width = spread * np.sqrt(1 + np.arange(1, periods + 1) / len(history))
    return pd.DataFrame({"Date": dates, "Projected": projected, "Upper": projected + 1.96 * width, "Lower": projected - 1.96 * width})
