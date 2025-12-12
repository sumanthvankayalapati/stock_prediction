"""
tesla_analysis.py
Simple script to reproduce the analysis done in the project folder.

Run: python tesla_analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("tesla_stock_sample.csv", parse_dates=["Date"]).sort_values("Date")
df['MA7'] = df['Close'].rolling(window=7, min_periods=1).mean()
df['MA30'] = df['Close'].rolling(window=30, min_periods=1).mean()
df['Daily Change'] = df['Close'].diff()
df['Pct Change'] = df['Close'].pct_change() * 100

print("Latest date:", df['Date'].iloc[-1].date())
print("Latest Close:", df['Close'].iloc[-1])
print("Latest MA7:", df['MA7'].iloc[-1])
print("Latest MA30:", df['MA30'].iloc[-1])
print("\nSaving plots to current directory...")

plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'], label='Close Price')
plt.plot(df['Date'], df['MA7'], label='MA7')
plt.plot(df['Date'], df['MA30'], label='MA30')
plt.legend()
plt.tight_layout()
plt.savefig("price_ma_plot.png")
plt.close()

plt.figure(figsize=(12,4))
plt.plot(df['Date'], df['Pct Change'], label='Daily % Change')
plt.axhline(0, linewidth=0.7)
plt.tight_layout()
plt.savefig("daily_pct_change.png")
plt.close()

print("Done.")
