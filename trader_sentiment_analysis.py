# Trader Performance vs Market Sentiment Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Starting Analysis...")

# Create charts folder
os.makedirs("charts", exist_ok=True)

# ----------------------------
# Load datasets
# ----------------------------

sentiment = pd.read_csv("data/fear_greed_index.csv")
trades = pd.read_csv("data/historical_data.csv")

print("Sentiment Dataset Shape:", sentiment.shape)
print("Trades Dataset Shape:", trades.shape)

# ----------------------------
# Convert date columns
# ----------------------------

sentiment['date'] = pd.to_datetime(sentiment['date'])

trades['Timestamp IST'] = pd.to_datetime(trades['Timestamp IST'], dayfirst=True)

trades['date'] = trades['Timestamp IST'].dt.date
trades['date'] = pd.to_datetime(trades['date'])

# ----------------------------
# Merge datasets
# ----------------------------

merged = pd.merge(trades, sentiment, on="date", how="left")

print("Merged Dataset Shape:", merged.shape)

# ----------------------------
# Missing values
# ----------------------------

print("\nMissing values")
print(merged.isnull().sum())

# ----------------------------
# Daily PnL per trader
# ----------------------------

daily_pnl = merged.groupby(['Account','date'])['Closed PnL'].sum().reset_index()

print("\nDaily PnL Sample")
print(daily_pnl.head())

# ----------------------------
# Trades per day
# ----------------------------

trades_per_day = merged.groupby('date').size()

# ----------------------------
# Average trade size
# ----------------------------

avg_trade_size = merged['Size USD'].mean()
print("\nAverage Trade Size:", avg_trade_size)

# ----------------------------
# Long vs Short Ratio
# ----------------------------

long_short = merged['Side'].value_counts(normalize=True)

print("\nLong vs Short Ratio")
print(long_short)

# ----------------------------
# PnL vs Sentiment Chart
# ----------------------------

pnl_sentiment = merged.groupby('classification')['Closed PnL'].mean()

plt.figure()
pnl_sentiment.plot(kind='bar')
plt.title("Average PnL during Fear vs Greed")
plt.xlabel("Market Sentiment")
plt.ylabel("Average Closed PnL")
plt.savefig("charts/pnl_vs_sentiment.png")
plt.close()

# ----------------------------
# PnL Distribution
# ----------------------------

plt.figure()
sns.boxplot(x='classification', y='Closed PnL', data=merged)
plt.title("PnL Distribution by Sentiment")
plt.savefig("charts/pnl_distribution.png")
plt.close()

# ----------------------------
# Long Short Behaviour
# ----------------------------

long_short_sentiment = pd.crosstab(merged['classification'], merged['Side'])

print("\nLong vs Short by Sentiment")
print(long_short_sentiment)

long_short_sentiment.plot(kind='bar', stacked=True)
plt.title("Long vs Short Positions by Sentiment")
plt.savefig("charts/long_short_behavior.png")
plt.close()

# ----------------------------
# Trader Segmentation
# ----------------------------

# Frequent traders
trader_activity = merged.groupby('Account').size()
frequent_traders = trader_activity[trader_activity > 20]

print("\nNumber of Frequent Traders:", len(frequent_traders))

# Consistent winners
trader_pnl = merged.groupby('Account')['Closed PnL'].sum()
consistent_winners = trader_pnl[trader_pnl > 0]

print("Number of Consistent Winning Traders:", len(consistent_winners))

print("\nAnalysis Completed Successfully")