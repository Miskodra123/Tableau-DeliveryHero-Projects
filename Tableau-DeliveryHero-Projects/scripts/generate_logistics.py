"""Generate Delivery Hero logistics dummy data (orders, couriers, delivery times)."""
import csv
import random
from datetime import datetime, timedelta

random.seed(42)

CITIES = [
    ("Berlin", "Germany", 52.5200, 13.4050),
    ("Madrid", "Spain", 40.4168, -3.7038),
    ("Istanbul", "Turkey", 41.0082, 28.9784),
    ("Bangkok", "Thailand", 13.7563, 100.5018),
    ("Seoul", "South Korea", 37.5665, 126.9780),
    ("Cairo", "Egypt", 30.0444, 31.2357),
    ("Buenos Aires", "Argentina", -34.6037, -58.3816),
    ("Stockholm", "Sweden", 59.3293, 18.0686),
    ("Athens", "Greece", 37.9838, 23.7275),
    ("Prague", "Czech Republic", 50.0755, 14.4378),
]

VENDOR_TYPES = ["Restaurant", "Grocery", "Pharmacy", "Convenience"]
COURIER_MODES = ["Bicycle", "E-bike", "Scooter", "Car", "Walking"]
ORDER_STATUS = ["Delivered", "Cancelled", "Late", "Refunded"]
STATUS_WEIGHTS = [0.85, 0.05, 0.07, 0.03]

start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
total_days = (end_date - start_date).days

rows = []
for i in range(8000):
    city, country, lat, lon = random.choice(CITIES)
    order_date = start_date + timedelta(days=random.randint(0, total_days))
    vendor_type = random.choice(VENDOR_TYPES)
    courier_mode = random.choices(
        COURIER_MODES, weights=[0.30, 0.35, 0.20, 0.10, 0.05]
    )[0]
    status = random.choices(ORDER_STATUS, weights=STATUS_WEIGHTS)[0]

    base_value = {"Restaurant": 22, "Grocery": 35, "Pharmacy": 18, "Convenience": 12}[vendor_type]
    order_value = round(base_value * random.uniform(0.5, 2.5), 2)
    delivery_fee = round(random.uniform(1.5, 5.5), 2)
    distance_km = round(random.uniform(0.5, 8.0), 2)
    delivery_minutes = int(distance_km * random.uniform(4, 8) + random.randint(5, 15))
    if status == "Late":
        delivery_minutes += random.randint(15, 40)

    rows.append({
        "order_id": f"DH-{i+1:06d}",
        "order_date": order_date.strftime("%Y-%m-%d"),
        "city": city,
        "country": country,
        "latitude": lat,
        "longitude": lon,
        "vendor_type": vendor_type,
        "courier_mode": courier_mode,
        "order_value_eur": order_value,
        "delivery_fee_eur": delivery_fee,
        "distance_km": distance_km,
        "delivery_minutes": delivery_minutes,
        "order_status": status,
        "customer_rating": random.choice([3, 4, 4, 5, 5, 5]) if status == "Delivered" else None,
    })

with open("Delivery Hero Logistics Analytics/Datasets/dh_logistics.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} logistics rows")
