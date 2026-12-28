import numpy as np
import pandas as pd


def add_technical_indicators(df):
    result = df.copy()
    close = result["Close"].astype(float)
    result["MA50"] = close.rolling(50, min_periods=1).mean()
    result["MA200"] = close.rolling(200, min_periods=1).mean()
    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14, min_periods=14).mean()
    loss = -delta.clip(upper=0).rolling(14, min_periods=14).mean()
    relative_strength = gain / loss.replace(0, np.nan)
    result["RSI"] = 100 - (100 / (1 + relative_strength))
    result.loc[(loss == 0) & (gain > 0), "RSI"] = 100
    result.loc[(loss == 0) & (gain == 0), "RSI"] = 50
    fast = close.ewm(span=12, adjust=False).mean()
    slow = close.ewm(span=26, adjust=False).mean()
    result["MACD"] = fast - slow
    result["MACD_signal"] = result["MACD"].ewm(span=9, adjust=False).mean()
    result["Daily_Return"] = close.pct_change()
    return result


def calculate_metrics(df):
    returns = df["Close"].astype(float).pct_change().dropna()
    volatility = returns.std(ddof=1) * np.sqrt(252) * 100 if len(returns) > 1 else 0.0
    sharpe = (returns.mean() / returns.std(ddof=1) * np.sqrt(252)) if len(returns) > 1 and returns.std(ddof=1) else 0.0
    total_return = (float(df["Close"].iloc[-1]) / float(df["Close"].iloc[0]) - 1) * 100
    return {"total_return": total_return, "annualized_volatility": volatility, "sharpe_ratio": float(sharpe)}


def calculate_sharpe_ratio(df):
    return calculate_metrics(df)["sharpe_ratio"]


def risk_level(df):
    volatility = calculate_metrics(df)["annualized_volatility"]
    if volatility < 15:
        return "Lower historical volatility"
    if volatility < 30:
        return "Moderate historical volatility"
    return "Higher historical volatility"
