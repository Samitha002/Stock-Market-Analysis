import yfinance as yf
import pandas as pd
from sqlalchemy import create_engine

print("Data download start ")
ticker = "RELIANCE.NS"
df = yf.download(ticker, start="2023-01-01", end="2025-12-31")

# Index-ah date column-ah mathuroam
df.reset_index(inplace=True)

# Unga SQL-la Stock_Name column irukurathaala, ithai add panroam
df['Stock_Name'] = 'RELIANCE'

# Ippo pymysql use panni connection create panroam
engine = create_engine('mysql+pymysql://root:Root123@localhost/stock_market_db')

try:
    # SQL-ku data-va anupuroam
    df.to_sql('stock_data', con=engine, if_exists='replace', index=False)
    print("Success! SQL Table")
except Exception as e:
    print(f" Error: {e}")