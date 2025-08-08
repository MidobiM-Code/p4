
import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup

def load_data():
    dates = pd.date_range(end=pd.Timestamp.today(), periods=100)
    prices = pd.Series(50000 + np.random.randn(100).cumsum()).abs()
    return pd.DataFrame({"date": dates, "price": prices})

def fetch_latest_price_tgju():
    url = "https://www.tgju.org/"
    response = requests.get(url, verify=False, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    price_tag = soup.find("td", {"class": "nf"})
    if price_tag:
        price_str = price_tag.text.strip().replace(",", "")
        try:
            return int(float(price_str))
        except:
            return 0
    return 0

def save_history(df):
    try:
        existing = pd.read_csv("history.csv")
        df = pd.concat([existing, df])
    except FileNotFoundError:
        pass
    df.to_csv("history.csv", index=False)

def load_history():
    try:
        return pd.read_csv("history.csv")
    except FileNotFoundError:
        return pd.DataFrame()
