# Delivery Hero Logistics Analytics

Interactive Tableau dashboard analyzing Delivery Hero order delivery operations across 10 global markets.

## Tableau Public Dashboard
> View this Delivery Hero Logistics Analytics Dashboard on Tableau Public — link to be added after publishing the workbook.

## Dataset

`Datasets/dh_logistics.csv` — 8,000 dummy delivery records covering Jan 2023 to Dec 2024.

| Field | Description |
|-------|-------------|
| order_id | Unique order identifier |
| order_date | Date the order was placed |
| city / country | Delivery location |
| latitude / longitude | Geo-coordinates for map view |
| vendor_type | Restaurant, Grocery, Pharmacy, Convenience |
| courier_mode | Bicycle, E-bike, Scooter, Car, Walking |
| order_value_eur | Order subtotal in EUR |
| delivery_fee_eur | Delivery fee charged |
| distance_km | Distance from vendor to customer |
| delivery_minutes | Total delivery time |
| order_status | Delivered, Cancelled, Late, Refunded |
| customer_rating | 3-5 star rating (Delivered orders only) |

## Business questions

1. Which cities have the highest order volume and revenue?
2. What is the average delivery time by courier mode?
3. Which vendor type drives the most cancellations or late deliveries?
4. How does customer rating correlate with delivery time?
5. Are there seasonal patterns in order volume across markets?

## Suggested charts

- Map view of cities sized by order count
- Bar chart of avg delivery time per courier mode
- Heatmap of order status by vendor type
- Time series of orders by month and country
- Scatter plot of delivery time vs customer rating

## Files

- `Datasets/dh_logistics.csv` — raw data
- `Workbook/` — place your `.twbx` Tableau workbook here
- `Screenshots/` — exported dashboard PNG goes here
