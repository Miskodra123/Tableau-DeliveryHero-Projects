# DH Foodmart Sales Analytics

Interactive Tableau dashboard analyzing Delivery Hero's quick-commerce grocery sales across 4 regions.

## Tableau Public Dashboard
> View this DH Foodmart Sales Analytics Dashboard on Tableau Public — link to be added after publishing the workbook.

## Dataset

`Datasets/dh_foodmart_sales.csv` — 12,000 dummy sales records covering Jan 2023 to Dec 2024, EUR 353K in total revenue.

| Field | Description |
|-------|-------------|
| order_id | Unique sale identifier |
| order_date | Date of purchase |
| region | Europe, MENA, Asia, Americas |
| city | City of order |
| category / sub_category | Product hierarchy |
| channel | App, Web, Phone |
| payment_method | Card, Cash, Wallet, Voucher |
| quantity | Items purchased |
| unit_price_eur | Price per unit |
| discount | Discount rate (0 to 0.2) |
| sales_eur | Net sale value |
| profit_eur | Net profit |
| customer_id | Anonymised customer ID |

## Business questions

1. Which categories and sub-categories drive revenue and profit?
2. How does performance vary by region and channel?
3. What is the impact of discounting on margin?
4. Which payment method is most common per region?
5. Who are the top customers by lifetime value?

## Suggested charts

- Treemap of sales by category and sub-category
- Bar chart of profit margin by region
- Line chart of monthly sales trend per region
- Pie/donut of channel mix
- Scatter of discount vs profit margin
- Top 10 customers table by lifetime value

## Files

- `Datasets/dh_foodmart_sales.csv` — raw transactions
- `Workbook/` — place your `.twbx` Tableau workbook here
- `Screenshots/` — exported dashboard PNG goes here
