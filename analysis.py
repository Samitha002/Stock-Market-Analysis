import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
import ast


engine = create_engine('mysql+pymysql://root:Root123@localhost/stock_market_db')
df = pd.read_sql("SELECT * FROM stock_data", con=engine)

new_cols = []
for col in df.columns:
    if "(" in col and "," in col:
        clean_name = col.split("'")[1]
        new_cols.append(clean_name)
    else:
        new_cols.append(col)

df.columns = new_cols
print("Cleaned Columns:", df.columns)

# 3. Data types-ah correct panrom
df['Date'] = pd.to_datetime(df['Date'])
df['Close'] = pd.to_numeric(df['Close'])
df = df.sort_values('Date')

df['MA50'] = df['Close'].rolling(window=50).mean()
df['MA200'] = df['Close'].rolling(window=200).mean()

plt.figure(figsize=(12, 6))
plt.plot(df['Date'], df['Close'], label='Reliance Actual Price', color='blue', alpha=0.4)
plt.plot(df['Date'], df['MA50'], label='50-Day Trend (Short term)', color='red')
plt.plot(df['Date'], df['MA200'], label='200-Day Trend (Long term)', color='green')

plt.title('Reliance Stock Trend Analysis - Cleaned Data')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.legend()
plt.grid(True)
plt.show()