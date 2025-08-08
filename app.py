
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from predictor import model
from predictor import utils

st.set_page_config(page_title="LSTM Dollar Predictor", layout="wide")

st.title("💵 Dollar Price Predictor with LSTM")

st.sidebar.header("Prediction Settings")
n_days = st.sidebar.slider("Number of Days to Predict", 1, 30, 7)

latest_price = utils.fetch_latest_price_tgju()
st.metric("Latest Dollar Price (IRR)", f"{latest_price:,}")

data = utils.load_data()
fig = px.line(data, x="date", y="price", title="Historical Dollar Prices")
st.plotly_chart(fig, use_container_width=True)

if st.button("Run Prediction"):
    forecast = model.predict_future(data["price"].values, n_days)
    forecast_dates = pd.date_range(start=data["date"].iloc[-1] + pd.Timedelta(days=1), periods=n_days)
    forecast_df = pd.DataFrame({"date": forecast_dates, "predicted_price": forecast})
    utils.save_history(forecast_df)
    st.success("Prediction completed and saved!")

    fig2 = px.line(forecast_df, x="date", y="predicted_price", title="Predicted Dollar Prices")
    st.plotly_chart(fig2, use_container_width=True)

if st.checkbox("Show Prediction History"):
    history = utils.load_history()
    st.dataframe(history)
