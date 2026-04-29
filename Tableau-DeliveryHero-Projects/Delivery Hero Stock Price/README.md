# Delivery Hero Stock Price

Interactive Tableau dashboard analyzing Delivery Hero (DHER.DE) stock price movements from 2020 to 2024.

## Tableau Public Dashboard
> View this Delivery Hero Stock Price Dashboard on Tableau Public — link to be added after publishing the workbook.

## Dataset

`Datasets/dh_stock_price.csv` — 1,304 trading-day records of dummy DHER.DE OHLC data.

| Field | Description |
|-------|-------------|
| date | Trading date |
| ticker | DHER.DE |
| open / high / low / close | Daily OHLC prices in EUR |
| volume | Shares traded |
| adj_close | Adjusted close price |

## Business questions

1. What is the long-term price trend across 2020 to 2024?
2. Which periods showed the highest volatility?
3. How did trading volume correlate with price movements?
4. What were the largest single-day price changes?
5. How does year-over-year performance compare?

## Suggested charts

- Candlestick chart of OHLC by month
- Line chart of close price with 50-day and 200-day moving averages
- Volume bars synced under price chart
- Calendar heatmap of daily returns
- Year-over-year % change comparison

## Files

- `Datasets/dh_stock_price.csv` — raw OHLC data
- `Workbook/` — place your `.twbx` Tableau workbook here
- `Screenshots/` — exported dashboard PNG goes here
