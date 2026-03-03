from prophet import Prophet
import pandas as pd

def forecast_price(df):
    prophet_df = df[["Date", "Close"]].copy()
    
    prophet_df.columns = ["ds", "y"]

    # 🔥 REMOVE TIMEZONE (IMPORTANT FIX)
    prophet_df["ds"] = prophet_df["ds"].dt.tz_localize(None)

    model = Prophet()
    model.fit(prophet_df)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    return forecast, model