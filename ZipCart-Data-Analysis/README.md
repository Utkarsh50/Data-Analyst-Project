# ZipCart Case Study — Business Data Analysis

> **Business question:** Where is ZipCart growing, what is weakening the customer experience, and which customer and operational opportunities should receive attention next?

This project analyses two years of ZipCart order, customer and product data using Python and Pandas. It moves from data validation and cleaning to revenue, customer, product, delivery and retention analysis, then translates the results into practical business recommendations.

**Analysis period:** 1 June 2024 – 31 May 2026  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook

---

## 1. Executive summary

ZipCart's revenue grew by **49.9% in Year 2**, reaching **₹31.16 lakh**. The growth was primarily volume-led: active customers increased by **81%**, while revenue per active customer declined by **17%**. At the same time, delivery performance is a clear customer-experience concern in Delhi and Mumbai. Deliveries taking more than 30 minutes average **3.33 stars**, compared with **4.43 stars** for faster deliveries.

The analysis points to three priorities:

1. Protect availability of Frozen Foods and Beverages, which together contribute **34.7% of revenue**.
2. Improve delivery capacity in Delhi and Mumbai, where **85% of deliveries taking over 30 minutes** occur.
3. Test a targeted Plus membership trial and measure its incremental impact before scaling it.

All monetary figures in this project represent **sales/revenue, not profit**.

---

## 2. Database table structure

The dataset is organised into three related tables. The `orders` table is the transaction-line fact table, while `customers` and `products` provide customer and product attributes.

### `customers`

| Column | Data type | Description | Key |
|---|---|---|---|
| `customer_id` | `object` | Unique identifier for each customer. | Primary key |
| `name` | `object` | Customer name. | — |
| `city` | `object` | Customer's city. | — |
| `signup_date` | `object` | Date the customer registered. | — |
| `plan` | `object` | Customer membership plan. | — |

### `orders`

| Column | Data type | Description | Key / role |
|---|---|---|---|
| `order_id` | `object` | Identifier for the order. Repeats when an order contains multiple product lines. | Order identifier |
| `customer_id` | `object` | Customer who placed the order. | Foreign key → `customers.customer_id` |
| `city` | `object` | City associated with the order. | Order attribute |
| `order_timestamp` | `object` | Timestamp when the order was placed. | Order timestamp |
| `delivered_timestamp` | `object` | Timestamp when the order was delivered; may be missing for cancelled orders. | Delivery timestamp |
| `status` | `object` | Order status, such as delivered or cancelled. | Order status |
| `product_id` | `object` | Product included in this order line. | Foreign key → `products.product_id` |
| `qty` | `int64` | Quantity of the product in the order line. | Quantity |
| `unit_price` | `float64` | Price per unit recorded for the order line. | Monetary value |
| `discount_pct` | `int64` | Discount percentage applied to the order line. | Discount |
| `delivery_mins` | `float64` | Delivery duration in minutes. | Delivery measure |
| `rating` | `float64` | Customer rating associated with the order. | Customer experience measure |

### `products`

| Column | Data type | Description | Key |
|---|---|---|---|
| `product_id` | `object` | Unique identifier for each product. | Primary key |
| `product_name` | `object` | Product name. | — |
| `category` | `object` | Product category. | — |
| `mrp` | `float64` | Maximum retail price listed for the product. | — |

### Relationships and analytical grain

```text
customers (1) ───────< orders >─────── (1) products
 customer_id             customer_id
                         product_id
```

- `customers.customer_id` is the primary key in `customers` and a foreign key in `orders`.
- `products.product_id` is the primary key in `products` and a foreign key in `orders`.
- One customer can be associated with multiple order rows; one product can appear in multiple order rows.
- The `orders` table contains product-level order lines, not necessarily one row per complete order. Aggregate by `order_id` before calculating order-level measures such as order count, AOV, delivery time or rating.
- The diagram's relationship labels are one-to-many from `customers` to `orders` and from `products` to `orders`.

**Data types note:** The data types shown above are the types read from the CSV files by Pandas. Date/time and numeric columns should be explicitly converted during analysis; CSV storage itself does not enforce database types.


## 10. Analytical workflow

### Phase 1 — Data understanding and quality checks

- Loaded the customers, orders and products tables.
- Reviewed dimensions, column types, null counts, distinct values and descriptive statistics.
- Checked the data grain and unique order count before calculating business KPIs.
- Identified inconsistent city labels, text-formatted prices, missing delivery fields and duplicate rows.

### Phase 2 — Data preparation

The review applies the following documented assumptions and cleaning decisions:

- Removed **70 exact duplicate rows**.
- Standardised city values to six cities.
- Converted timestamp fields to datetime and numeric price fields to numeric types.
- Removed the rupee symbol from text-formatted prices.
- Filled missing unit prices using the matched product's MRP; the recorded prices matched MRP.
- Kept delivery time, delivered timestamp and rating blank for cancelled orders.
- Calculated line revenue as quantity × unit price × (1 − discount).
- Grouped item rows to the order level whenever the metric describes an order.

**Important treatment of returns:** Returned orders remain in revenue because refund amounts are not present in the source data. Revenue may therefore be overstated by the value of returned orders.

### Phase 3 — Business analysis

The analysis covers:

- Revenue by month, city, product and category.
- Year-over-year growth by city.
- Order-level average order value and order volume.
- Cancellation rates by category.
- Delivery-time distribution and city-level late-delivery share.
- Customer ratings and their relationship with delivery time.
- Free vs Plus membership performance.
- Spend-based customer segmentation.
- Registered customers who have never placed an order.
- Ordering time-of-day patterns.

### Phase 4 — Visual analysis

Four chart images extracted from the supplied case-study report are stored in [`visualizations/charts/`](visualizations/charts/). A consolidated showcase is available at [`visualizations/ZipCart_Fiverr_Portfolio_Showcase.png`](visualizations/ZipCart_Fiverr_Portfolio_Showcase.png).

---

## 10. Key findings and business interpretation

### Finding 1 — Revenue is growing, but growth is driven by customer acquisition

| Metric | Year 1 | Year 2 | Change |
|---|---:|---:|---:|
| Revenue | ₹20.78 lakh | ₹31.16 lakh | **+49.9%** |
| Active customers | 882 | 1,596 | **+81%** |
| Revenue per active customer | ₹2,356 | ₹1,952 | **−17%** |

**What the analysis shows:** Revenue increased because the active customer base expanded substantially. However, revenue generated per active customer declined.

**Business interpretation:** Growth is positive, but the business should not rely only on acquiring more customers. Improving repeat purchase behaviour and customer value is also important.

**What to monitor:** Monthly active customers, repeat purchase rate, orders per customer, average order value and revenue per active customer.

### Finding 2 — Every city grew, with different growth rates

| City | Year-over-year revenue growth |
|---|---:|
| Pune | **77.97%** |
| Mumbai | **62.49%** |
| Delhi | **54.54%** |
| Bengaluru | **42.18%** |
| Hyderabad | **35.01%** |
| Chennai | **32.18%** |

**What the analysis shows:** Pune recorded the fastest percentage growth, while Chennai recorded the slowest. Bengaluru remained the largest city by revenue, contributing approximately ₹15.01 lakh across the two-year period and recording 2,863 orders.

**Business interpretation:** Percentage growth and absolute revenue scale tell different stories. Pune is a strong growth market, while Bengaluru remains the largest established market.

**What to monitor:** City-level revenue, order volume, AOV and customer growth together rather than ranking cities on growth percentage alone.

### Finding 3 — Frozen Foods and Beverages are important revenue categories

- Frozen Foods contributes **17.91%** of total revenue and leads in four of the six cities.
- Beverages contributes approximately **16.8%**.
- Together, the two categories account for **34.71%** of revenue.
- October and November together account for approximately **19%–20%** of revenue.

**Business interpretation:** Availability of these categories is commercially important, particularly before the October–November demand period. The dataset does not contain stockout records, so the analysis identifies revenue exposure rather than proving that stockouts have occurred.

**What to monitor:** Category revenue share, product availability, days out of stock and seasonal demand.

### Finding 4 — Delivery delays are strongly associated with lower ratings

| Delivery group | Average rating |
|---|---:|
| Delivered within 30 minutes | **4.43 / 5** |
| Delivered in over 30 minutes | **3.33 / 5** |

The correlation between delivery time and rating is **−0.65**, indicating a strong negative association in the analysed delivered orders.

**Business interpretation:** Delivery time is the clearest measured operational factor associated with lower customer ratings. This is an association, not proof that delivery time is the only cause of dissatisfaction.

**What to monitor:** Share of deliveries over 30 minutes, average delivery time, rating by delivery-time band and city-level customer ratings.

### Finding 5 — Delhi and Mumbai account for most late deliveries

| City | Deliveries over 30 minutes |
|---|---:|
| Delhi | **53.47%** |
| Mumbai | **41.05%** |
| Chennai | 8.37% |
| Pune | 6.73% |
| Hyderabad | 5.34% |
| Bengaluru | 3.18% |

Delhi and Mumbai together account for **85% of all deliveries taking more than 30 minutes**. They also have the lowest average ratings among the large cities analysed: Delhi at approximately 3.61 and Mumbai at 3.75.

**Business interpretation:** A targeted operational intervention in these two cities is likely to be more useful than applying the same delivery changes across every city.

**What to monitor:** Late-delivery share by city and time slot, with particular attention to evening demand.

### Finding 6 — Dairy has an unusually high cancellation rate

- Overall order cancellation rate: **7.97%**.
- Dairy cancellation rate: **14.86%**.
- Dairy cancellations: **581 orders**.
- Dairy is approximately **6.89 percentage points above** the overall rate.

**Business interpretation:** Dairy is the clearest category-level cancellation outlier. The available data does not include cancellation reasons, so the underlying cause cannot be identified from this dataset alone.

**What to investigate next:** Review cancellation reasons, product availability, fulfilment issues and customer-support records for Dairy orders.

### Finding 7 — Plus members show higher observed customer value

| Metric | Free | Plus |
|---|---:|---:|
| Active customers | 1,116 | 507 |
| Orders per customer | 5.02 | 8.67 |
| Average order value | ₹479.84 | ₹569.78 |
| Revenue share | 51.76% | 48.24% |

Plus members order **72.7% more often** and spend **18.7% more per order** than Free members. They represent about **31.2% of active customers** and contribute **48.2% of revenue**.

**Business interpretation:** Plus membership is associated with higher observed customer value. Membership is not randomly assigned, so these differences do not establish that the plan itself causes higher spending.

**What to test:** A controlled trial with a matched holdout group before a full membership promotion.

### Finding 8 — A relatively small customer segment contributes a large share of revenue

| Spend segment | Share of active customers | Share of revenue |
|---|---:|---:|
| Low | 42.08% | 12.99% |
| Mid | 37.28% | 38.17% |
| High | 17.50% | 37.11% |
| VIP | 3.14% | 11.73% |

High and VIP customers together represent **20.6% of active customers** but contribute **48.8% of revenue**.

**Business interpretation:** Retaining High and VIP customers is important because a relatively small group contributes nearly half of sales. The Low segment is larger but contributes a smaller share of revenue.

**What to monitor:** Monthly retention, purchase frequency and revenue contribution by spend segment.

### Finding 9 — A meaningful group of registered customers has never ordered

- Registered customers: **2,000**.
- Customers with no orders: **377 (18.85%)**.
- Of these, **151** registered in 2022 or 2023 and still had no orders during the analysis period.

**Business interpretation:** The older inactive group is a potential reactivation audience. Recent sign-ups should be treated differently because they have had less time to place a first order.

**What to test:** A first-order campaign for older inactive sign-ups, measured against a random holdout group.

### Finding 10 — Evening is the busiest ordering period

| Time slot | Share of orders |
|---|---:|
| Evening (17:00–23:00) | **51.16%** |
| Morning (06:00–11:00) | 24.95% |
| Afternoon (12:00–16:00) | 20.06% |
| Night (00:00–05:00) | 3.83% |

**Business interpretation:** More than half of orders arrive during the evening slot. Delivery capacity planning should account for this concentration, especially in Delhi and Mumbai.

---

## 10. Recommendations and action plan

The recommendations below are prioritised by business relevance. Each includes the evidence, proposed owner, measurement approach and limitations.

### Recommendation 1 — Protect Frozen Foods and Beverages availability before peak season

**Action**
- Set minimum stock levels for Frozen Foods and Beverages.
- Plan replenishment ahead of October and November.
- Review availability weekly during the peak period.

**Why this matters**
- The two categories contribute **34.7% of revenue**.
- October and November together account for approximately **19%–20% of revenue**.

**Potential business exposure**
- Approximately **₹9.0 lakh annual revenue** is associated with these categories. This is revenue at stake, not a forecast gain; the dataset does not contain stockout records.

**Owner:** Inventory and Category Management  
**Success metric:** Days out of stock for each category  
**Suggested target:** Zero stockout days during October and November  
**Timeline:** Prepare minimum stock levels in Q1 2027 for the October 2027 peak.

### Recommendation 2 — Improve delivery capacity in Delhi and Mumbai

**Action**
- Review delivery capacity and route coverage in Delhi and Mumbai.
- Start with the evening peak, when **51.16% of orders** arrive.
- Set a 30-minute delivery target and review performance weekly.

**Why this matters**
- Delhi and Mumbai account for **85% of deliveries over 30 minutes**.
- Their late-delivery shares are **53.5%** and **41.1%**, respectively.
- Late deliveries average 3.33 stars compared with 4.43 for faster deliveries.

**Potential business impact**
- If Delhi and Mumbai achieved Bengaluru's observed late-delivery rate of 3.2%, the analysis estimates approximately **720 fewer late deliveries per year** (about 1,442 over two years). This is a benchmark scenario, not a guaranteed operational outcome.

**Owner:** Operations and Logistics  
**Success metric:** Share of deliveries over 30 minutes in each city  
**Suggested target:** Below 10%  
**Timeline:** Start in Q1 2027 and review monthly.

### Recommendation 3 — Test a Plus membership trial before scaling

**Action**
- Offer a 30-day Plus trial to selected Free members in the Mid and Low spend tiers.
- Keep a matched group that does not receive the offer.
- Compare orders and revenue per customer after 90 days.
- Expand only if the test group improves against the holdout.

**Why this matters**
- Plus members order **72.7% more often** and spend **18.7% more per order** in the observed data.
- Revenue per active customer declined by 17% in Year 2.

**Potential upside**
- Converting 15% of active Free members (about 167 customers) could add approximately **₹2.1 lakh annual revenue** if the full observed difference were attributable to the plan. This is an upper-bound scenario, not a forecast; membership selection effects and trial costs are not captured.

**Owner:** Marketing and Growth  
**Success metric:** Orders and revenue per customer in the test group versus the holdout after 90 days  
**Timeline:** Run in Q1 2027 and decide after 90 days.

---

## 10. Further opportunities identified

These are additional investigations, separate from the three primary recommendations:

1. **Investigate Dairy cancellations:** Review the 581 cancelled Dairy orders and identify the most common cancellation reason. The analysis estimates that matching the platform cancellation rate could mean about 270 fewer cancellations over two years, but this requires validation with reason-level data.
2. **Reactivate older inactive customers:** Test a first-order offer for the 151 customers who signed up in 2022 or 2023 and never ordered. Measure the 60-day activation rate against a holdout group.
3. **Improve source data:** Add cancellation and return reason codes, refund amounts and product margin. These fields would make it possible to explain cancellations and returns and measure their financial impact.

---

## 10. Data limitations and interpretation guardrails

- **Revenue is not profit:** Cost, margin and fulfilment expense are not available.
- **Returns:** Returned orders remain in revenue because refund amounts are absent.
- **Membership comparison:** Plus membership is not randomly assigned; observed differences are associations, not causal effects.
- **Seasonality:** Two years of data provide limited evidence for separating recurring seasonal patterns from growth.
- **Cancellation and return causes:** Reason codes are missing, so the analysis can identify where rates are high but not why.
- **Stock availability:** No stockout data is available, so inventory recommendations are based on category revenue exposure.
- **Delivery and ratings:** The relationship between delivery time and rating is observational and should not be presented as proof of causation.

---

## 10. Repository contents

```text
ZipCart-Data-Analysis/
├── README.md
├── requirements.txt
├── PROJECT_INVENTORY.json
├── data/
│   ├── orders.csv
│   ├── customers.csv
│   ├── products.csv
│   └── README.md
├── docs/
│   └── dataset_relationship_diagram.webp
├── notebooks/
│   ├── Zipcart_Analysis.ipynb
│   └── Zipcart_Code_Only.ipynb
├── src_zipcart_analysis.py
└── visualizations/
    ├── ZipCart_Fiverr_Portfolio_Showcase.png
    └── charts/
        └── [extracted chart images]
```

### Run the project

```bash
pip install -r requirements.txt
jupyter notebook
```

Open `notebooks/Zipcart_Code_Only.ipynb` to review the question-and-code workflow without saved cell outputs, or `notebooks/Zipcart_Analysis.ipynb` to inspect the original supplied notebook.

---

## 10. Project takeaway

The central business message is that **ZipCart is growing, but its next stage of growth depends on improving customer value and operational consistency—not only acquiring more customers.**

The analysis identifies three practical priorities: protect high-contribution categories, address delivery delays in the two cities with the greatest concentration of late orders, and test membership initiatives with controlled measurement.

*Prepared as an analytical case study using the supplied ZipCart dataset, notebook and Data Analyst Review document.*
