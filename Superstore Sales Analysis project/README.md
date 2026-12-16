# Superstore Sales Analysis – Discount Losses and Seasonal Sales Patterns

**Author:** Utkarsh  
**Project type:** Data Analytics / Exploratory Data Analysis  
**Tools:** Python, Pandas, Matplotlib, Jupyter Notebook / Google Colab  
**Dataset:** Sample Superstore (Kaggle), 2014–2017

## Business problem

This project investigates two business questions:

1. Are discounts reducing Superstore's profitability, and where are the losses concentrated?
2. How have sales, profit and orders changed over four years, and what seasonal patterns should the business plan for?

The analysis is descriptive. It identifies patterns in the historical data; it does not prove what customers would have purchased without a discount.

## Project structure

```text
Superstore Sales Analysis project/
├── Dataset/
│   └── Sample - Superstore.csv
├── Python Analysis/
│   └── Superstore_Sales_Analysis.ipynb
├── Report/
│   └── Superstore_Sales_Analysis.pdf
├── README.md
└── requirements.txt
```

## How to run

### Google Colab
1. Open `Python Analysis/Superstore_Sales_Analysis.ipynb` in Google Colab.
2. Upload `Dataset/Sample - Superstore.csv` when prompted, or place it in the notebook's working directory.
3. Run the notebook from top to bottom.

### Local Jupyter
1. Download or clone this project.
2. Install dependencies: `pip install -r requirements.txt`
3. Open the notebook and run all cells.

The notebook looks for the CSV in `../Dataset/` first, then in the current working directory. If neither path exists, it asks for a CSV upload.

## Key findings

- Overall sales were **$2,297,201**, profit was **$286,397**, and profit margin was **12.5%**.
- Full-price order lines earned a **29.5%** margin; lines discounted by 20% earned **11.8%**; every observed discount level from 30% upward had a negative margin.
- The **1,393** order lines discounted by 30% or more generated **$362,770** in sales but lost **$135,376**.
- Furniture had the weakest category margin at **2.5%**, despite contributing 32.3% of sales.
- Orders increased from **969 in 2014 to 1,687 in 2017** (+74%), while sales increased 51%.
- September, November and December were the three highest-sales months in every year. November 2017 was the best month at **$118,448**.
- December 2017 sales were **13.6% lower** than December 2016.

## Recommendations from the analysis

1. Stop offering discounts of 30% or more unless a controlled test demonstrates incremental profit.
2. Set a stricter discount policy for Furniture and review Tables, Storage and Supplies, which already lose money in the 10–20% discount band.
3. Test future promotions against a no-discount comparison group and evaluate incremental profit, not only units sold.
4. Plan stock and staffing for September, November and December; investigate the December 2017 decline.

## Analysis workflow

1. Load the CSV using the `windows-1252` encoding.
2. Inspect data types, missing values, duplicates and key uniqueness.
3. Convert order and ship dates to datetime.
4. Trim extra spaces from product names and standardise Postal Code as five-character text.
5. Validate value ranges and retain genuine loss-making transactions.
6. Create year, month and discount-band helper columns.
7. Analyse category performance, discount margins, sub-category losses, order quantities and sales seasonality.
8. Communicate findings with charts and business recommendations.

## Important limitations

- The dataset ends in December 2017; patterns may have changed since then.
- The dataset has no underlying cost, returns or marketing fields, so the supplied Profit field is used as-is.
- Discount and volume comparisons are observational and cannot establish causation.
- Product IDs are reused for some different product names; product-level results are therefore approximate.
- Small groups and unusually large orders can affect individual discount-level results.

## Files

- The notebook contains the reproducible Python analysis and charts.
- The PDF report contains the written analysis, methodology, findings and recommendations.
- The raw CSV is included in `Dataset/`.
