# Trader Performance vs Market Sentiment Analysis

## Overview

This project analyzes the relationship between **Bitcoin market sentiment (Fear vs Greed)** and **trader performance** using historical trading data. The goal is to understand how market sentiment influences trader behavior, profitability, and risk-taking patterns.

The analysis combines trader transaction data with the Bitcoin Fear & Greed Index to uncover insights into trading strategies under different market conditions.

---

## Objectives

* Analyze trader performance under different market sentiments.
* Identify behavioral patterns during **Fear** and **Greed** market phases.
* Visualize trading metrics such as PnL, trading frequency, and position types.
* Provide strategy recommendations based on the analysis.

---

## Data Sources

1. **Fear & Greed Index Dataset**

   * Contains daily sentiment classification for the cryptocurrency market.
   * Categories include **Fear**, **Extreme Fear**, **Greed**, and **Extreme Greed**.

2. **Historical Trader Data**

   * Includes transaction-level data from traders such as:

     * Account ID
     * Timestamp
     * Trade Side (Long/Short)
     * Trade Size
     * Closed Profit and Loss (PnL)

---

## Methodology

### 1. Data Preprocessing

* Converted timestamp columns into proper datetime format.
* Extracted trading dates from timestamps.
* Cleaned and standardized dataset columns.
* Handled missing values where necessary.

### 2. Data Integration

* Merged trading data with sentiment data using the **date** column.

### 3. Feature Analysis

Key metrics analyzed include:

* Daily PnL per trader
* Average trade size
* Trading frequency
* Long vs Short trading behavior
* Performance under different sentiment conditions

### 4. Visualization

Visualizations were generated to better understand the patterns between trader performance and market sentiment.

---

## Visualizations

### PnL vs Market Sentiment

Shows the average trader profit during different market sentiment conditions.

![PnL vs Sentiment](charts/pnl_vs_sentiment.png)

---

### PnL Distribution by Sentiment

Displays how trader profits and losses vary during Fear and Greed periods.

![PnL Distribution](charts/pnl_distribution.png)

---

### Long vs Short Trading Behavior

Illustrates how traders choose long or short positions depending on market sentiment.

![Long vs Short Behavior](charts/long_short_behavior.png)

---

## Key Insights

1. **Higher Trading Activity During Greed**

   * Traders tend to place more trades during Greed periods, indicating higher market participation when optimism increases.

2. **Profitability Trends**

   * Average trader profitability is generally higher during Greed periods compared to Fear periods.

3. **Risk Behavior Changes**

   * During Fear periods, traders appear more cautious and take fewer aggressive positions.

---

## Strategy Recommendations

### 1. Risk Management During Fear

Traders should reduce leverage and position sizes during Fear periods to limit exposure to high volatility and uncertain market conditions.

### 2. Momentum Strategies During Greed

Momentum-based strategies may perform better during Greed sentiment, as bullish market conditions often encourage upward price movement.

### 3. Sentiment-Aware Trading

Incorporating sentiment indicators such as the Fear & Greed Index into trading strategies can help traders better align their risk-taking behavior with overall market psychology.

---

## Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn

---

## Project Structure

trader-sentiment-analysis
│
├── data
│   ├── fear_greed_index.csv
│   └── historical_data.csv
│
├── charts
│   ├── pnl_vs_sentiment.png
│   ├── pnl_distribution.png
│   └── long_short_behavior.png
│
├── trader_sentiment_analysis.py
└── README.md

---

## Conclusion

This analysis highlights how **market sentiment plays a significant role in trader decision-making and performance**. By combining trading data with sentiment indicators, traders and analysts can gain valuable insights into market behavior and improve trading strategies.

---

## Author

Data Analysis Internship Assignment Submission
