"""Generate DH Foodmart (Delivery Hero quick-commerce) dummy sales data."""
import csv
import random
from datetime import datetime, timedelta

random.seed(99)

REGIONS = {
    "Europe": ["Berlin", "Madrid", "Stockholm", "Athens", "Prague", "Vienna"],
    "MENA": ["Cairo", "Riyadh", "Dubai", "Amman"],
    "Asia": ["Bangkok", "Seoul", "Singapore", "Taipei"],
    "Americas": ["Buenos Aires", "Bogota", "Santiago", "Lima"],
}

CATEGORIES = {
    "Fresh Produce": ["Fruits", "Vegetables", "Herbs"],
    "Dairy & Eggs":  ["Milk", "Cheese", "Yogurt", "Eggs"],
    "Beverages":     ["Soft Drinks", "Water", "Juice", "Coffee"],
    "Snacks":        ["Chips", "Chocolate", "Nuts", "Cookies"],
    "Pantry":        ["Pasta", "Rice", "Sauces", "Oils"],
    "Frozen":        ["Pizza", "Ice Cream", "Frozen Meals"],
    "Household":     ["Cleaning", "Paper Goods", "Laundry"],
    "Personal Care": ["Hair Care", "Skin Care", "Oral Care"],
}

CHANNELS = ["App", "Web", "Phone"]
PAYMENT = ["Card", "Cash", "Wallet", "Voucher"]

start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
total_days = (end_date - start_date).days

rows = []
for i in range(12000):
    region = random.choice(list(REGIONS.keys()))
    city = random.choice(REGIONS[region])
    category = random.choices(
        list(CATEGORIES.keys()),
        weights=[0.18, 0.14, 0.16, 0.14, 0.12, 0.10, 0.10, 0.06],
    )[0]
    sub_category = random.choice(CATEGORIES[category])

    order_date = start_date + timedelta(days=random.randint(0, total_days))
    channel = random.choices(CHANNELS, weights=[0.78, 0.18, 0.04])[0]
    payment = random.choices(PAYMENT, weights=[0.55, 0.15, 0.25, 0.05])[0]

    base = {
        "Fresh Produce": 4, "Dairy & Eggs": 6, "Beverages": 5,
        "Snacks": 3, "Pantry": 7, "Frozen": 9,
        "Household": 8, "Personal Care": 11,
    }[category]

    quantity = random.randint(1, 6)
    unit_price = round(base * random.uniform(0.7, 2.2), 2)
    discount = random.choices([0, 0.05, 0.10, 0.20], weights=[0.65, 0.15, 0.15, 0.05])[0]
    sales = round(unit_price * quantity * (1 - discount), 2)
    margin_rate = {
        "Fresh Produce": 0.12, "Dairy & Eggs": 0.18, "Beverages": 0.22,
        "Snacks": 0.30, "Pantry": 0.20, "Frozen": 0.25,
        "Household": 0.28, "Personal Care": 0.35,
    }[category]
    profit = round(sales * margin_rate - sales * discount * 0.4, 2)

    rows.append({
        "order_id": f"FM-{i+1:06d}",
        "order_date": order_date.strftime("%Y-%m-%d"),
        "region": region,
        "city": city,
        "category": category,
        "sub_category": sub_category,
        "channel": channel,
        "payment_method": payment,
        "quantity": quantity,
        "unit_price_eur": unit_price,
        "discount": discount,
        "sales_eur": sales,
        "profit_eur": profit,
        "customer_id": f"C-{random.randint(1, 1500):05d}",
    })

with open("DH Foodmart Sales Analytics/Datasets/dh_foodmart_sales.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} sales rows")
total_sales = sum(r["sales_eur"] for r in rows)
total_profit = sum(r["profit_eur"] for r in rows)
print(f"Total sales: EUR {total_sales:,.2f}")
print(f"Total profit: EUR {total_profit:,.2f}")
