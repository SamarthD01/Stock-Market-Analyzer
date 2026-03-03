# 📊 Advanced Stock Market Analyzer

## 📌 Project Overview

The Advanced Stock Market Analyzer is a financial analytics platform built using Python and Streamlit.  
It allows users to analyze stock performance, evaluate risk, simulate investments, and forecast future prices using time-series modeling.

This project demonstrates real-world financial data analysis and machine learning integration.

## 📸 Application Preview

<img src="assets/app_screenshot.png" width="800">

## 🚀 Features

✔ Historical stock data retrieval using Yahoo Finance API  
✔ Moving Averages (MA50 & MA200)  
✔ RSI (Relative Strength Index)  
✔ Sharpe Ratio Calculation  
✔ Risk Classification (Low / Medium / High)  
✔ ₹10,000 Portfolio Simulation  
✔ 30-Day Price Forecast using Prophet  
✔ Interactive Web Dashboard using Streamlit  

---

## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- yfinance
- Prophet
- Streamlit
- Matplotlib

---

## 📂 Project Structure


Stock-Market-Analyzer/
│
├── data/ # Stored stock CSV files
├── notebooks/ # EDA and experimentation
├── src/ # Core logic (data loading, analysis, forecasting)
├── app.py # Streamlit web app
├── requirements.txt # Dependencies
└── README.md


---

## 📊 How It Works

1. User enters stock ticker (e.g., RELIANCE.NS).
2. Data is fetched from Yahoo Finance.
3. Technical indicators are calculated.
4. Risk metrics are computed.
5. Investment simulation is performed.
6. Forecasting model predicts next 30 days.
7. Results displayed in interactive dashboard.

---

## ▶️ How To Run Locally

### Step 1: Clone Repository


git clone <your-repo-link>
cd Stock-Market-Analyzer


### Step 2: Create Virtual Environment


python -m venv .venv
..venv\Scripts\Activate


### Step 3: Install Dependencies


pip install -r requirements.txt


### Step 4: Run App


python -m streamlit run app.py


---

## 📈 Sample Tickers (NSE)

- RELIANCE.NS
- TCS.NS
- INFY.NS
- HDFCBANK.NS

---

## 💼 Resume Description

Developed an advanced financial analytics platform implementing technical indicators (MA, RSI), portfolio risk metrics (Sharpe Ratio), investment simulation, and ML-based time-series forecasting using Prophet. Deployed interactive dashboard using Streamlit.

---

## 🔮 Future Improvements

- Add MACD indicator
- Add Backtesting Strategy
- Compare Multiple Stocks
- Deploy on Streamlit Cloud
- Add SQL database integration

---

## 👨‍💻 Author

Samarth Dhangare  
B.Tech Computer Science Engineering  
Aspiring Data Analyst / Python Developer