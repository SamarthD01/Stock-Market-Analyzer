# MarketLens — Stock Market Analyzer

An interactive Streamlit dashboard for reviewing stock price history, technical indicators, basic historical risk statistics, and an explicitly exploratory linear trend projection.

## Features

- Historical prices and 50/200 session moving averages
- RSI and MACD indicators
- Period return, annualized historical volatility, and Sharpe ratio
- Hypothetical buy-and-hold value calculator
- Experimental linear trend chart with an illustrative residual band
- CSV export of the retrieved data and indicators
- Empty data and download errors are handled with user-facing messages

## Run on Windows

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Examples of NSE symbols: `RELIANCE.NS`, `TCS.NS`, `INFY.NS`, `HDFCBANK.NS`. Data is requested from Yahoo Finance using `yfinance`; network access and symbol coverage are required.

## Notes

The dashboard uses adjusted historical prices where available. Volatility and Sharpe ratio are historical summaries, not guarantees of future risk or performance. The trend projection is a simple least-squares line fitted to recent prices and is not a validated forecasting model. This project is for education and analysis, not investment advice.
