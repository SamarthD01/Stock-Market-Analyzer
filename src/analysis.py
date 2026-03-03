import pandas as pd
import numpy as np

def add_technical_indicators(df):
    df["MA50"] = df["Close"].rolling(50).mean()
    df["MA200"] = df["Close"].rolling(200).mean()

    # RSI Calculation
    delta = df["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))

    return df


def calculate_sharpe_ratio(df):
    daily_return = df["Close"].pct_change()
    sharpe_ratio = (daily_return.mean() / daily_return.std()) * np.sqrt(252)
    return sharpe_ratio


def risk_level(df):
    volatility = df["Close"].pct_change().std()

    if volatility < 0.01:
        return "Low Risk"
    elif volatility < 0.02:
        return "Medium Risk"
    else:
        return "High Risk"