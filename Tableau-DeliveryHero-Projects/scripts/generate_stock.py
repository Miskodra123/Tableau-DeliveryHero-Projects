"""Generate Delivery Hero (DHER.DE) dummy stock price data."""
import csv
import random
import math
from datetime import datetime, timedelta

random.seed(7)

start_date = datetime(2020, 1, 2)
end_date = datetime(2024, 12, 31)

price = 70.0
rows = []
current = start_date

while current <= end_date:
    if current.weekday() < 5:
        drift = -0.0003
        if current.year == 2020 and current.month >= 6:
            drift = 0.0015
        elif current.year == 2021 and current.month <= 6:
            drift = 0.0010
        elif current.year == 2021 and current.month > 6:
            drift = -0.0020
        elif current.year == 2022:
            drift = -0.0025
        elif current.year == 2023:
            drift = -0.0005
        elif current.year == 2024:
            drift = 0.0008

        shock = random.gauss(0, 0.025)
        price *= math.exp(drift + shock)
        price = max(price, 15.0)

        open_p = price * random.uniform(0.99, 1.01)
        close_p = price
        high_p = max(open_p, close_p) * random.uniform(1.001, 1.025)
        low_p = min(open_p, close_p) * random.uniform(0.975, 0.999)
        volume = int(random.uniform(800_000, 6_000_000))

        rows.append({
            "date": current.strftime("%Y-%m-%d"),
            "ticker": "DHER.DE",
            "open": round(open_p, 2),
            "high": round(high_p, 2),
            "low": round(low_p, 2),
            "close": round(close_p, 2),
            "volume": volume,
            "adj_close": round(close_p, 2),
        })
    current += timedelta(days=1)

with open("Delivery Hero Stock Price/Datasets/dh_stock_price.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} trading days")
print(f"First: {rows[0]['date']} close={rows[0]['close']}")
print(f"Last:  {rows[-1]['date']} close={rows[-1]['close']}")
