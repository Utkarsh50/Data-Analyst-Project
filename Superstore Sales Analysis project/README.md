# Superstore Sales Analysis – Discount Losses and Seasonal Sales Patterns

**Author:** Utkarsh  
**Tools:** Python, Pandas, NumPy, Matplotlib, Jupyter Notebook / Google Colab  
**Dataset:** Sample Superstore (Kaggle), 2014–2017

## Business problem
This project investigates whether discounting is reducing profitability, where discount-related losses are concentrated, and how sales, profit and orders change over time.

## Project structure
```
Superstore Sales Analysis project/
├── Dataset/
│   └── README.md
├── Python Analysis/
│   ├── Superstore_Sales_Analysis.ipynb
│   └── superstore_analysis.py
├── Report/
│   └── README.md
├── README.md
└── requirements.txt
```

## How to run
1. Download the **Sample Superstore** CSV dataset from Kaggle.
2. Save it as `Dataset/Sample - Superstore.csv`.
3. Install dependencies with `pip install -r requirements.txt`.
4. Open `Python Analysis/Superstore_Sales_Analysis.ipynb` in Jupyter or Google Colab and run the cells.

The notebook runs the reusable analysis script. The script loads the CSV with the `windows-1252` encoding and exports charts to a `charts/` folder.

## Key findings
- Total sales: **$2,297,201**; total profit: **$286,397**; overall margin: **12.5%**.
- Full-price order lines earned a **29.5%** margin; lines discounted by 20% earned **11.8%**.
- Every observed discount level from 30% upward had a negative margin.
- The **1,393** order lines discounted by 30% or more generated **$362,770** in sales but lost **$135,376**.
- Furniture had the weakest category margin at **2.5%**, contributing 32.3% of sales but only 6.4% of profit.
- Orders grew **74%** from 2014 to 2017, while sales grew 51%.
- September, November and December were the top sales months in every year. November 2017 was the best month at **$118,448**.
- December 2017 sales were **13.6%** below December 2016.

## Recommendations
1. End discounts of 30% or more unless controlled testing demonstrates incremental profit.
2. Set a stricter discount cap for Furniture and review Tables, Storage and Supplies before offering 10–20% discounts.
3. Evaluate promotions on incremental profit against a no-discount control group, not units sold alone.
4. Plan stock and staffing around September, November and December; investigate the December 2017 decline.

## Limitations
This is descriptive analysis, not causal proof. Profit is used as supplied because the dataset has no underlying cost, returns or marketing fields. Product IDs are reused for some different product names, small groups can be unreliable, and the data ends in December 2017.
