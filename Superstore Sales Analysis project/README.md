# Superstore Sales Analysis – Discount Losses and Seasonal Sales Patterns

**Author:** Utkarsh  
**Project type:** Data Analytics / Exploratory Data Analysis  
**Tools:** Python, Pandas, NumPy, Matplotlib, Jupyter Notebook / Google Colab  
**Dataset:** Sample Superstore (Kaggle), 2014–2017

## Business problem

This project investigates whether discounting is reducing profitability, where the losses are concentrated, whether discounted order lines are associated with higher quantities, and how sales have changed across categories and seasons. The analysis is descriptive: it identifies patterns in historical transactions but does not prove what customers would have purchased without a discount.

## Project workflow

```mermaid
flowchart TD
    A[Sample Superstore CSV] --> B[Load data with Pandas]
    B --> C[Initial inspection]
    C --> D[Data cleaning and validation]
    D --> E[Create year, month and discount bands]
    E --> F[Exploratory Data Analysis]
    F --> G[Discount and profitability]
    F --> H[Category and sub-category performance]
    F --> I[Order quantity and volume]
    F --> J[Sales trends and seasonality]
    G --> K[Interpret findings]
    H --> K
    I --> K
    J --> K
    K --> L[Business insights and recommendations]
    L --> M[Notebook, charts and PDF report]
```

## Key charts and visualizations

The charts below are generated from the included dataset and notebook. Each chart title states the main insight. Green and red are used consistently for positive and negative margins in the profitability charts.

### 1. Discounts above 20% lose money

![Profit margin by discount level](Visualizations/01_discount_margin.png)

**What it shows:** Margin is positive through 20% off and negative at every observed discount level from 30% upward. The dashed line marks the overall 12.5% profit margin.

### 2. Eight of nine sub-categories earn money at full price but lose it at 30% or more off

![Sub-category margins at full price and 30%+ off](Visualizations/02_subcategory_discount_margin.png)

**What it shows:** Heavy discounting is associated with negative margins in eight of the nine compared sub-categories. Copiers is the exception, but its heavy-discount sample contains only nine lines.

### 3. Discounted orders are not consistently larger

![Average units per order line by sub-category](Visualizations/03_units_per_order_line.png)

**What it shows:** Average units per order line vary by sub-category; heavy discounts do not consistently correspond to larger quantities.

### 4. Furniture grew slowest of the three categories

![Sales by category and year](Visualizations/04_sales_by_category_year.png)

**What it shows:** Annual sales by category from 2014 to 2017. Furniture also has the weakest category margin (2.5%).

### 5. Sales peak in September, November and December every year

![Monthly sales by year](Visualizations/05_monthly_sales_seasonality.png)

**What it shows:** The same three months lead sales in each year. November 2017 is the strongest month; December 2017 declined 13.6% versus December 2016.

## Key findings

- Overall sales were **$2,297,201**, profit was **$286,397**, and profit margin was **12.5%**.
- Full-price lines earned a **29.5%** margin; lines discounted by 20% earned **11.8%**; every observed discount level from 30% upward had a negative margin.
- The **1,393** order lines discounted by 30% or more generated **$362,770** in sales but lost **$135,376**.
- Eight of nine compared sub-categories were loss-making at 30%+ off. Binders, Tables, Machines and Bookcases accounted for about **81%** of the heavy-discount loss.
- Furniture had the weakest category margin at **2.5%**, despite contributing 32.3% of sales.
- Orders increased from **969 in 2014 to 1,687 in 2017** (+74%), while sales increased 51%. Average order value declined from about $500 to $435.
- September, November and December were the three highest-sales months in every year. November 2017 was the best month at **$118,448**.
- December 2017 sales were **13.6% lower** than December 2016.

## Recommendations

1. Stop offering discounts of 30% or more unless a controlled test demonstrates incremental profit.
2. Start discount-policy reviews with Binders, Tables, Machines and Bookcases.
3. Review Tables, Storage and Supplies at 10–20% off; investigate Supplies pricing and costs.
4. Set a Furniture-specific discount cap and monitor its margin.
5. Evaluate promotions on incremental profit, not units sold alone.
6. Plan stock and staffing for September, November and December; investigate the December 2017 shortfall.

## Project structure

```text
Superstore Sales Analysis project/
├── Dataset/
│   ├── Sample - Superstore.csv
│   └── README.md
├── Python Analysis/
│   └── Superstore_Sales_Analysis.ipynb
├── Visualizations/
│   ├── 01_discount_margin.png
│   ├── 02_subcategory_discount_margin.png
│   ├── 03_units_per_order_line.png
│   ├── 04_sales_by_category_year.png
│   └── 05_monthly_sales_seasonality.png
├── Report/
│   └── Superstore_Sales_Analysis.pdf
├── README.md
└── requirements.txt
```

## How to run

### Google Colab
1. Open `Python Analysis/Superstore_Sales_Analysis.ipynb` in Google Colab.
2. Upload `Dataset/Sample - Superstore.csv` or upload the project folder to your Drive and adjust the path if needed.
3. Run the notebook from top to bottom.

### Local Jupyter
1. Clone or download the project.
2. Install dependencies with `pip install -r requirements.txt`.
3. Open the notebook and run all cells.

## Limitations

- The dataset ends in December 2017; patterns may have changed since.
- The supplied Profit field is used as-is; cost, returns and marketing fields are not available.
- Discount and volume comparisons are observational and cannot establish causation.
- Product IDs are reused for some different product names; product-level results are approximate.
- Small groups and unusually large orders can affect individual discount-level results.
