import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.analysis import add_technical_indicators, calculate_metrics
from src.data_loader import load_stock_data
from src.forecast import forecast_price

st.set_page_config(page_title="MarketLens | Stock Analyzer", page_icon="📈", layout="wide")

st.markdown("""
<style>
.block-container{max-width:1320px;padding-top:2rem;padding-bottom:3rem}
[data-testid="stMetric"]{background:linear-gradient(135deg,rgba(24,38,63,.85),rgba(17,27,45,.92));border:1px solid rgba(148,163,184,.16);padding:18px 20px;border-radius:14px}
[data-testid="stMetricLabel"]{color:#9aabc3}
div[data-testid="stSidebar"]{border-right:1px solid rgba(148,163,184,.14)}
</style>
""", unsafe_allow_html=True)

st.title("📈 MarketLens")
st.caption("Stock performance, technical indicators, and exploratory risk analysis")

with st.sidebar:
    st.header("Analysis setup")
    ticker_symbols = st.multiselect(
        "Ticker symbol",
        ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS", "ITC.NS", "BHARTIARTL.NS", "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"],
        default=["RELIANCE.NS"],
        help="Select one or more stocks. The first selected ticker is the main view; all selected tickers appear in Compare stocks.",
    )
    custom_tickers = st.text_input("Add other ticker symbols", placeholder="e.g. WIPRO.NS, TSLA", help="Optional: separate additional Yahoo Finance ticker symbols with commas.")
    period = st.selectbox("History", ["6mo", "1y", "2y", "5y", "10y"], index=3)
    investment = st.number_input("Hypothetical starting investment (₹)", min_value=1000, max_value=100000000, value=100000, step=10000)
    st.divider()
    st.caption("Market data is retrieved from Yahoo Finance via yfinance. Availability and accuracy depend on that service.")

@st.cache_data(ttl=900, show_spinner=False)
def get_data(symbol, history):
    raw = load_stock_data(symbol, history)
    if raw is None or raw.empty:
        return pd.DataFrame()
    return add_technical_indicators(raw)

custom_symbols = [item.strip().upper() for item in custom_tickers.split(",") if item.strip()]
all_symbols = list(dict.fromkeys(ticker_symbols + custom_symbols))
if not all_symbols:
    st.info("Select at least one ticker symbol in the sidebar to begin.")
    st.stop()
symbol = all_symbols[0]
compare_tickers = all_symbols[1:]

try:
    with st.spinner(f"Loading {symbol} market history…"):
        df = get_data(symbol, period)
except Exception as exc:
    st.error(f"Could not load data for {symbol}. Check the ticker and your internet connection, then try again.")
    st.caption(f"Details: {exc}")
    st.stop()

if df.empty or "Close" not in df or len(df) < 2:
    st.warning("No usable price history was returned. Try a different ticker or history range.")
    st.stop()

metrics = calculate_metrics(df)
last = float(df["Close"].iloc[-1])
previous = float(df["Close"].iloc[-2])
change = (last / previous - 1) * 100 if previous else 0
first = float(df["Close"].iloc[0])
end_value = investment * last / first if first else investment

m1,m2,m3,m4,m5 = st.columns(5)
m1.metric("Latest close", f"{last:,.2f}", f"{change:+.2f}% day")
m2.metric("Period return", f"{metrics['total_return']:+.2f}%")
m3.metric("Annualized volatility", f"{metrics['annualized_volatility']:.2f}%")
m4.metric("Sharpe ratio", f"{metrics['sharpe_ratio']:.2f}")
m5.metric("Hypothetical value", f"₹{end_value:,.0f}", f"₹{end_value-investment:+,.0f}")
st.caption(f"{symbol} · {len(df):,} trading sessions · {df['Date'].min():%d %b %Y} to {df['Date'].max():%d %b %Y} · Values in the source currency; investment example assumes a single buy and hold, excluding fees, taxes, and dividends.")

price_tab, indicators_tab, forecast_tab, compare_tab, data_tab = st.tabs(["Price & performance", "Technical indicators", "Forecast lab", "Compare stocks", "Data"])
with price_tab:
    st.subheader("Price history")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.Date,y=df.Close,name="Close",line=dict(color="#55d6be",width=2.5)))
    if df.MA50.notna().any(): fig.add_trace(go.Scatter(x=df.Date,y=df.MA50,name="50-day average",line=dict(color="#f4b860",width=1.5)))
    if df.MA200.notna().any(): fig.add_trace(go.Scatter(x=df.Date,y=df.MA200,name="200-day average",line=dict(color="#a78bfa",width=1.5)))
    fig.update_layout(height=440,template="plotly_dark",margin=dict(l=10,r=10,t=20,b=10),hovermode="x unified",legend=dict(orientation="h",y=1.1),yaxis_title="Price")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("Daily trading volume")
    vol=go.Figure(go.Bar(x=df.Date,y=df.Volume,name="Volume",marker_color="#5579a8"))
    vol.update_layout(height=230,template="plotly_dark",margin=dict(l=10,r=10,t=10,b=10),yaxis_title="Shares")
    st.plotly_chart(vol,use_container_width=True)
with indicators_tab:
    c1,c2=st.columns(2)
    with c1:
        st.metric("Latest RSI (14)", f"{df.RSI.iloc[-1]:.1f}" if pd.notna(df.RSI.iloc[-1]) else "Not available", help="A momentum indicator, commonly viewed on a 0–100 scale. It is not a standalone buy or sell signal.")
        rsi=go.Figure(); rsi.add_trace(go.Scatter(x=df.Date,y=df.RSI,name="RSI",line=dict(color="#71c7ec",width=2))); rsi.add_hline(y=70,line_dash="dot",line_color="#e07a7a"); rsi.add_hline(y=30,line_dash="dot",line_color="#71c7a8"); rsi.update_layout(height=320,template="plotly_dark",margin=dict(l=10,r=10,t=10,b=10),yaxis=dict(range=[0,100],title="RSI")); st.plotly_chart(rsi,use_container_width=True)
    with c2:
        st.metric("Latest MACD", f"{df.MACD.iloc[-1]:.3f}" if pd.notna(df.MACD.iloc[-1]) else "Not available")
        macd=go.Figure(); macd.add_trace(go.Scatter(x=df.Date,y=df.MACD,name="MACD",line=dict(color="#a78bfa"))); macd.add_trace(go.Scatter(x=df.Date,y=df.MACD_signal,name="Signal",line=dict(color="#f4b860"))); macd.update_layout(height=320,template="plotly_dark",margin=dict(l=10,r=10,t=10,b=10),yaxis_title="MACD"); st.plotly_chart(macd,use_container_width=True)
    st.info("Technical indicators summarize past prices. They can lag and do not predict future returns reliably.")
with forecast_tab:
    st.subheader("Experimental trend projection")
    st.write("A simple linear trend fitted to recent closing prices, shown for exploration only. It does not model market events or provide a reliable price target.")
    horizon=st.slider("Projection horizon (trading days)",7,60,30)
    if st.button("Build exploratory projection",type="primary"):
        projected=forecast_price(df,horizon)
        fig=go.Figure(); fig.add_trace(go.Scatter(x=df.Date.tail(180),y=df.Close.tail(180),name="Historical close",line=dict(color="#55d6be",width=2))); fig.add_trace(go.Scatter(x=projected.Date,y=projected.Projected,name="Linear trend (illustrative)",line=dict(color="#f4b860",dash="dash",width=2))); fig.add_trace(go.Scatter(x=projected.Date,y=projected.Upper,mode="lines",line=dict(width=0),showlegend=False,hoverinfo="skip")); fig.add_trace(go.Scatter(x=projected.Date,y=projected.Lower,mode="lines",line=dict(width=0),fill="tonexty",fillcolor="rgba(244,184,96,.14)",name="Illustrative range",hoverinfo="skip")); fig.update_layout(height=430,template="plotly_dark",margin=dict(l=10,r=10,t=20,b=10),hovermode="x unified",yaxis_title="Price"); st.plotly_chart(fig,use_container_width=True)
    else:
        st.info("Choose a projection horizon and build the exploratory chart.")
with compare_tab:
    st.subheader("Compare historical performance")
    st.write("Each price series is rebased to 100 at its first available session. This makes percentage changes easier to compare across different price scales.")
    symbols = list(dict.fromkeys([symbol] + compare_tickers))
    comparison = go.Figure()
    summary = []
    failed = []
    for compare_symbol in symbols:
        try:
            compare_df = df if compare_symbol == symbol else get_data(compare_symbol, period)
            if compare_df.empty or len(compare_df) < 2:
                failed.append(compare_symbol)
                continue
            normalized = compare_df.Close / compare_df.Close.iloc[0] * 100
            comparison.add_trace(go.Scatter(x=compare_df.Date, y=normalized, name=compare_symbol, mode="lines"))
            compare_metrics = calculate_metrics(compare_df)
            summary.append({"Ticker": compare_symbol, "Start": compare_df.Date.iloc[0].date(), "End": compare_df.Date.iloc[-1].date(), "Period return (%)": round(compare_metrics["total_return"], 2), "Annualized volatility (%)": round(compare_metrics["annualized_volatility"], 2)})
        except Exception:
            failed.append(compare_symbol)
    if summary:
        comparison.update_layout(height=430, template="plotly_dark", margin=dict(l=10,r=10,t=20,b=10), hovermode="x unified", yaxis_title="Growth of 100 (rebased)", legend=dict(orientation="h",y=1.1))
        st.plotly_chart(comparison, use_container_width=True)
        st.dataframe(pd.DataFrame(summary).sort_values("Period return (%)", ascending=False), use_container_width=True, hide_index=True)
    else:
        st.info("Select at least one valid ticker in the sidebar to compare.")
    if failed:
        st.warning("No usable data was returned for: " + ", ".join(failed) + ". Check symbol spelling or data availability.")
    st.caption("Comparison uses each ticker’s own available dates within the selected history window. Returns exclude transaction costs and taxes and are not a recommendation.")

with data_tab:
    st.subheader("Historical prices and indicators")
    st.dataframe(df.sort_values("Date",ascending=False),use_container_width=True,hide_index=True)
    st.download_button("Download data as CSV",df.to_csv(index=False).encode("utf-8"),file_name=f"{symbol.lower().replace('.','_')}_history.csv",mime="text/csv")

st.divider()
st.caption("For education and analysis only. This dashboard is not investment advice. Historical performance and illustrative projections do not guarantee future results.")


