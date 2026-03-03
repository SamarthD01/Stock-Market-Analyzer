import streamlit as st
from src.data_loader import load_stock_data
from src.analysis import add_technical_indicators, calculate_sharpe_ratio, risk_level
from src.forecast import forecast_price

st.title("Advanced Stock Market Analyzer")

ticker = st.text_input("Enter Stock Ticker", "RELIANCE.NS")

df = load_stock_data(ticker)
df = add_technical_indicators(df)

st.subheader("Price & Moving Averages")
st.line_chart(df.set_index("Date")[["Close", "MA50", "MA200"]])

st.subheader("RSI Indicator")
st.line_chart(df.set_index("Date")[["RSI"]])

# Sharpe Ratio
sharpe = calculate_sharpe_ratio(df)
st.write("Sharpe Ratio:", round(sharpe, 2))

# Risk Level
st.write("Risk Level:", risk_level(df))

# Portfolio Simulation
investment = 10000
df["Investment_Value"] = investment * (df["Close"] / df["Close"].iloc[0])
st.write("₹10,000 Investment Value Today:", round(df["Investment_Value"].iloc[-1], 2))

# Forecast
if st.button("Forecast Next 30 Days"):
    forecast, model = forecast_price(df)
    st.write(forecast.tail(30))