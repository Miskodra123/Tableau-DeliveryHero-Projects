# Tableau Delivery Hero Projects

Learnt Data Visualization and Data Analytics with Tableau by solving 3 realistic analytics projects themed around Delivery Hero. All data is synthetic and generated for portfolio/learning purposes only — not affiliated with Delivery Hero SE.

## Projects

1. [Delivery Hero Logistics Analytics](./Delivery%20Hero%20Logistics%20Analytics) — order delivery operations across 10 global markets
2. [Delivery Hero Stock Price](./Delivery%20Hero%20Stock%20Price) — DHER.DE OHLC analysis 2020 to 2024
3. [DH Foodmart Sales Analytics](./DH%20Foodmart%20Sales%20Analytics) — quick-commerce grocery sales across 4 regions

## Tableau Public

> View all Tableau dashboards on the Tableau Public profile — link to be added after publishing.

## Goals

- Create 3 interactive dashboards and publish them online to share
- Connect to different data sources such as Excel, Google Sheets and Cloud Servers
- Create a variety of charts including bar charts, line charts, donut charts, maps, tables and dual-axis charts
- Create calculated fields including IF statements
- Create sets, hierarchies and groups
- Understand how joins work
- Apply Level Of Detail (LOD) calculations
- Use dashboard actions to create interactive dashboards

## Repo structure

```
Tableau-DeliveryHero-Projects/
├── Delivery Hero Logistics Analytics/
│   ├── Datasets/
│   │   └── dh_logistics.csv
│   ├── Screenshots/
│   ├── Workbook/
│   └── README.md
├── Delivery Hero Stock Price/
│   ├── Datasets/
│   │   └── dh_stock_price.csv
│   ├── Screenshots/
│   ├── Workbook/
│   └── README.md
├── DH Foodmart Sales Analytics/
│   ├── Datasets/
│   │   └── dh_foodmart_sales.csv
│   ├── Screenshots/
│   ├── Workbook/
│   └── README.md
├── scripts/
│   ├── generate_logistics.py
│   ├── generate_stock.py
│   └── generate_foodmart.py
└── README.md
```

## How to use

1. Open the relevant `.csv` from the project's `Datasets/` folder in Tableau Desktop
2. Build your dashboard following the suggested charts in the project README
3. Save the `.twbx` packaged workbook to the project's `Workbook/` folder
4. Export a PNG of the final dashboard to `Screenshots/`
5. Publish to Tableau Public and update the README with the link

## Regenerating data

All datasets are synthetic and reproducible. From repo root:

```bash
python scripts/generate_logistics.py
python scripts/generate_stock.py
python scripts/generate_foodmart.py
```

## Disclaimer

This is a portfolio project. All data is randomly generated and does not reflect any real Delivery Hero operations, financials, or stock performance.
