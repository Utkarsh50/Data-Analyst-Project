# ZipCart Case Study — Data Analysis

## Project overview
A two-year analysis of ZipCart orders, customers, and products covering **1 June 2024 to 31 May 2026**. The project uses Python and Pandas to inspect, clean, and analyse the supplied dataset, then translate the findings into business recommendations.

## Dataset
The source archive is included under `data/`. It contains the input files supplied for this case study:
- `orders.csv`
- `customers.csv`
- `products.csv`

The dataset relationship diagram is available in `docs/dataset_relationship_diagram.webp`.

## Repository contents
- `notebooks/Zipcart_Analysis.ipynb` — original notebook supplied for this project.
- `notebooks/Zipcart_Code_Only.ipynb` — same question/Markdown and code-cell structure, with saved outputs removed.
- `src_zipcart_analysis.py` — Python code cells extracted from the notebook, in notebook order.
- `data/` — supplied dataset archive contents.
- `visualizations/charts/` — 4 embedded chart images extracted from the supplied DOCX report.
- `visualizations/ZipCart_Fiverr_Portfolio_Showcase.png` — one combined portfolio graphic containing the extracted charts and key case-study metrics.
- `docs/` — dataset relationship diagram.

## Key findings from the supplied case-study report
- Revenue increased **49.9%** to **₹31.16 lakh** in Year 2.
- Active customers increased **81%**, while spend per active customer declined **17%**.
- Orders delivered in over 30 minutes averaged **3.33 stars**, compared with **4.43 stars** for faster orders.
- Delhi and Mumbai accounted for **85%** of late deliveries.
- Frozen Foods and Beverages contributed **34.7%** of revenue.

## Analytical scope
The report covers data understanding, data quality checks and cleaning, revenue trends, city and category analysis, customer segmentation, cancellations and returns, delivery performance, and customer ratings.

## Important notes
- The original notebook is preserved without rewriting its cells.
- The extracted `.py` file contains the notebook's code cells in their original order; execute the notebook for the original interactive workflow.
- Outputs are not reproduced in the extracted script.
- Chart images are extracted from the DOCX as supplied. Their filenames are numbered in extraction order.

## How to run
1. Install dependencies: `pip install -r requirements.txt`
2. Open `notebooks/Zipcart_Analysis.ipynb` in Jupyter.
3. Update dataset paths if your local folder layout differs from the notebook's original paths.

