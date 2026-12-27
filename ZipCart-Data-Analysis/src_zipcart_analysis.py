"""ZipCart case study analysis — code extracted from the supplied notebook."""

# Original notebook code cells are preserved in notebooks/Zipcart_Analysis.ipynb


# ================== Notebook code cell 1 ==================
# Upgrade gdown and download using the file ID directly (without --id flag)
!pip install --upgrade --quiet gdown
!gdown 1mXuYc9lVibtildYodhglEerDYaj_wew9 -O shell_download.zip


# ================== Notebook code cell 2 ==================
# Unzip the downloaded file using shell commands as well
!unzip -q shell_download.zip


# ================== Notebook code cell 3 ==================
import pandas as pd
import numpy as np


# ================== Notebook code cell 4 ==================
customers = pd.read_csv('customers.csv')
orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')


# ================== Notebook code cell 8 ==================
print(customers.shape)
print(orders.shape)
print(products.shape)


# ================== Notebook code cell 9 ==================
customers.head()


# ================== Notebook code cell 10 ==================
orders.head()


# ================== Notebook code cell 11 ==================
products.head()


# ================== Notebook code cell 12 ==================
customers.info()


# ================== Notebook code cell 13 ==================
orders.info()


# ================== Notebook code cell 14 ==================
products.info()


# ================== Notebook code cell 15 ==================
customers.describe()


# ================== Notebook code cell 16 ==================
orders.describe()


# ================== Notebook code cell 17 ==================
products.describe()


# ================== Notebook code cell 18 ==================
orders.nunique()


# ================== Notebook code cell 19 ==================
orders['order_id'].nunique()


# ================== Notebook code cell 22 ==================
# Load raw unit price data
raw_prices = pd.read_csv('orders.csv')['unit_price'].astype(str)

def get_precise_format(val):
    val = val.strip()
    if val == 'nan':
        return "Missing / NaN"

    has_rupee = '₹' in val
    has_comma = ',' in val

    if has_rupee and has_comma:
        return "Rupee Symbol & Commas (e.g., ₹1,200.00)"
    elif has_rupee:
        return "Rupee Symbol Only (e.g., ₹120.00)"
    elif has_comma:
        return "Commas Only (e.g., 1,200.00)"
    else:
        return "Plain Numeric Decimal (e.g., 120.00)"

format_summary = raw_prices.map(get_precise_format).value_counts()
print("--- Summary of Unit Price String Formats ---")
print(format_summary)


# ================== Notebook code cell 23 ==================
# Remove currency symbol and whitespace, then convert to numeric/float
orders['unit_price'] = orders['unit_price'].str.replace('₹', '', regex=False).str.strip()
orders['unit_price'] = pd.to_numeric(orders['unit_price'], errors='coerce')

# Display the converted column to verify
display(orders['unit_price'].head())


# ================== Notebook code cell 24 ==================
orders.info()


# ================== Notebook code cell 27 ==================
orders[orders.duplicated()==True]


# ================== Notebook code cell 28 ==================
# Print shape before removal
print(f"Shape before removing duplicates: {orders.shape}")

# Remove duplicate rows (keeping the first occurrence)
orders = orders.drop_duplicates()

# Print shape after removal to confirm
print(f"Shape after removing duplicates: {orders.shape}")


# ================== Notebook code cell 31 ==================
# Count the missing values in delivered_timestamp
null_count = orders['delivered_timestamp'].isna().sum()
print(f"Number of missing delivered_timestamp entries: {null_count}\n")

# Group by status to see why they are missing
print("Order status distribution for missing delivery timestamps:")
display(orders[orders['delivered_timestamp'].isna()]['status'].value_counts())


# ================== Notebook code cell 32 ==================
# Inspect the rows where unit_price is missing (NaN)
missing_prices = orders[orders['unit_price'].isna()]
print(f"Number of rows with missing unit_price: {len(missing_prices)}\n")

# Display the unique products with missing unit prices and a sample of the rows
print("Unique product IDs with missing unit prices:")
print(missing_prices['product_id'].unique())
print("\nSample of rows with missing unit prices:")
display(missing_prices.head(10))


# ================== Notebook code cell 33 ==================
products.head()


# ================== Notebook code cell 34 ==================
products[products['product_id'] == 'P088']


# ================== Notebook code cell 35 ==================
orders[orders['product_id'] == 'P088']


# ================== Notebook code cell 36 ==================
mrp_map = products.set_index('product_id')['mrp']
orders['unit_price'] = orders['unit_price'].fillna(orders['product_id'].map(mrp_map))


# ================== Notebook code cell 37 ==================
missing_count = orders['unit_price'].isna().sum()
print(f"Remaining missing values in unit_price: {missing_count}")
display(orders.loc[missing_prices.index, ['order_id', 'product_id', 'unit_price']].head(10))


# ================== Notebook code cell 38 ==================
missing_cities = orders['city'].isna().sum()
print(f"Number of missing values in the 'city' column: {missing_cities}")


# ================== Notebook code cell 39 ==================
print("--- Customers Missing Values ---")
display(customers.isna().sum())

print("\n--- Orders Missing Values ---")
display(orders.isna().sum())

print("\n--- Products Missing Values ---")
display(products.isna().sum())


# ================== Notebook code cell 42 ==================
customers['signup_date'] = pd.to_datetime(customers['signup_date'])


# ================== Notebook code cell 43 ==================
customers.info()


# ================== Notebook code cell 44 ==================
orders.info()


# ================== Notebook code cell 45 ==================
orders['order_timestamp'] = pd.to_datetime(orders['order_timestamp'])
orders['delivered_timestamp'] = pd.to_datetime(orders['delivered_timestamp'])


# ================== Notebook code cell 46 ==================
orders.info()


# ================== Notebook code cell 47 ==================
customers['signup_month'] = customers['signup_date'].dt.to_period('M').astype(str)


# ================== Notebook code cell 48 ==================
# Extract month (YYYY-MM) and hour (0-23)
orders['order_month'] = orders['order_timestamp'].dt.to_period('M').astype(str)
orders['order_hour'] = orders['order_timestamp'].dt.hour

# Keep delivered columns in consistent formats as well
orders['delivered_month'] = orders['delivered_timestamp'].dt.to_period('M').astype(str)
orders['delivered_hour'] = orders['delivered_timestamp'].dt.hour


# ================== Notebook code cell 51 ==================
orders['city'].value_counts()


# ================== Notebook code cell 52 ==================
# Clean whitespace and convert to Title Case
orders['city'] = orders['city'].astype(str).str.strip().str.title()

# Map abbreviations and legacy names to their standard canonical names
city_mapping = {
    'Blr': 'Bengaluru',
    'Bangalore': 'Bengaluru',
    'Bombay': 'Mumbai',
    'Madras': 'Chennai',
    'Hyd': 'Hyderabad' ,
    'New Delhi': 'Delhi'
}

orders['city'] = orders['city'].replace(city_mapping)

# Display the new standardized value counts to verify consistency
print("Standardized City Counts:")
display(orders['city'].value_counts())


# ================== Notebook code cell 55 ==================
# Calculate final paid amount for each row: qty * unit_price * (1 - discount_pct / 100)
orders['total_price'] = orders['qty'] * orders['unit_price'] * (1 - orders['discount_pct'] / 100.0)

# Calculate the total across all rows
grand_total = orders['total_price'].sum()

print(f"Total actual payment across all rows: ₹{grand_total:,.2f}")
display(orders[['order_id', 'qty', 'unit_price', 'discount_pct', 'total_price']].head())


# ================== Notebook code cell 57 ==================
# Reset index of the orders DataFrame to make it continuous after dropping duplicates
orders = orders.reset_index(drop=True)

# Confirm the new shape and index range
print(f"New orders shape: {orders.shape}")
print(f"Index range: {orders.index.min()} to {orders.index.max()}")
display(orders.head())


# ================== Notebook code cell 59 ==================
orders.to_csv('orders_clean.csv', index=False)
print("Orders table successfully saved to 'orders_clean.csv'")


# ================== Notebook code cell 62 ==================
orders_clean = pd.read_csv('orders_clean.csv')


# ================== Notebook code cell 63 ==================
orders_clean['order_id'].nunique()


# ================== Notebook code cell 64 ==================
order_summary = orders_clean.groupby('order_id').agg(total_qty=('qty', 'sum'),total_value=('total_price', 'sum')).reset_index()

avg_items_per_order = order_summary['total_qty'].mean()
average_order_value = order_summary['total_value'].mean()

print(f"Total Orders Received: {len(order_summary):,}")
print(f"Typical Items per Order (Mean): {avg_items_per_order:.2f} items")
print(f"Average Order Value (AOV): ₹{average_order_value:.2f}")

display(order_summary.head())


# ================== Notebook code cell 66 ==================
status_counts = orders_clean.groupby('status')['order_id'].nunique()

total_orders = orders_clean['order_id'].nunique()
status_shares = (status_counts / total_orders) * 100

status_summary = pd.DataFrame({'Order Count': status_counts,'Share (%)': status_shares.round(2)}).sort_values(by='Order Count', ascending=False)

display(status_summary)


# ================== Notebook code cell 68 ==================
order_level_df = orders_clean.groupby('order_id').agg(
    city=('city', 'first'),
    status=('status', 'first'),
    rating=('rating', 'first'),
    order_value=('total_price', 'sum')
).reset_index()

filtered_orders = order_level_df[
    (order_level_df['city'] == 'Bengaluru') &
    (order_level_df['status'] == 'DELIVERED') &
    (order_level_df['rating'] == 5.0) &
    (order_level_df['order_value'] > 1000)
]

print(f"Number of delivered, 5-star rated orders in Bengaluru worth > ₹1,000: {len(filtered_orders)}")
display(filtered_orders.head())


# ================== Notebook code cell 69 ==================
order_level_df.head()


# ================== Notebook code cell 71 ==================
# 1. Filter orders for ORD-00110
order_detail = orders_clean[orders_clean['order_id'] == 'ORD-00110']

# 2. Merge with customers to get the customer's name
order_with_customer = pd.merge(order_detail, customers, on='customer_id', how='left', suffixes=('', '_cust'))

# 3. Merge with products to get product names
order_full = pd.merge(order_with_customer, products, on='product_id', how='left', suffixes=('', '_prod'))

# Extract customer details
customer_name = order_full['name'].iloc[0]
customer_id = order_full['customer_id'].iloc[0]
total_value = order_full['total_price'].sum()

print(f"Order ID: ORD-00110")
print(f"Placed by: {customer_name} ({customer_id})")
print(f"Total Order Value: ₹{total_value:.2f}\n")

# Display the items contained in this order
display(order_full[['product_id', 'product_name', 'qty', 'unit_price', 'discount_pct', 'total_price']])


# ================== Notebook code cell 73 ==================
# 1. Aggregate to order-level and get total value
order_totals = orders_clean.groupby('order_id').agg(
    customer_id=('customer_id', 'first'),
    city=('city', 'first'),
    status=('status', 'first'),
    total_items=('qty', 'sum'),
    total_value=('total_price', 'sum')
).reset_index()

# 2. Merge with customer details to check if plan types or signup dates are common
order_totals_merged = pd.merge(order_totals, customers, on='customer_id', how='left')

# 3. Sort to find the top 10 orders with the highest values
top_10_orders = order_totals_merged.sort_values(by='total_value', ascending=False).head(10)

# Display the top 10 orders
print("--- Top 10 Orders by Total Value ---")
display(top_10_orders[['order_id', 'customer_id', 'name', 'city_x', 'plan', 'status', 'total_items', 'total_value']])

# Calculate what they have in common programmatically
print("\n--- Analysis of Commonalities ---")
print(f"Cities involved: {top_10_orders['city_x'].unique()}")
print(f"Customer Plans: {top_10_orders['plan'].value_counts().to_dict()}")
print(f"Order Statuses: {top_10_orders['status'].value_counts().to_dict()}")
print(f"Average items in these top orders: {top_10_orders['total_items'].mean():.1f}")


# ================== Notebook code cell 75 ==================
# Calculate active customers (unique customers who placed at least one order)
active_customers = orders_clean['customer_id'].nunique()
total_customers = len(customers)

# Calculate active products (unique products sold at least once)
active_products = orders_clean['product_id'].nunique()
total_products = len(products)

print(f"Active Customers: {active_customers} out of {total_customers} registered customers ({active_customers/total_customers*100:.1f}%)")
print(f"Active Products: {active_products} out of {total_products} products sold ({active_products/total_products*100:.1f}%)")


# ================== Notebook code cell 76 ==================
# Identify products that didn't sell
sold_product_ids = set(orders_clean['product_id'].unique())
all_product_ids = set(products['product_id'].unique())
unsold_product_ids = list(all_product_ids - sold_product_ids)

# Retrieve details of unsold products
unsold_products = products[products['product_id'].isin(unsold_product_ids)]

print(f"Number of unsold products: {len(unsold_products)}")
display(unsold_products)


# ================== Notebook code cell 80 ==================
# 1. Group by product_id and calculate total revenue (total_price)
product_revenue = orders_clean.groupby('product_id')['total_price'].sum().reset_index()

# 2. Merge with the products metadata to get product names and details
product_revenue_merged = pd.merge(product_revenue, products, on='product_id', how='left')

# 3. Sort by total revenue and extract the top 5
top_5_products = product_revenue_merged.sort_values(by='total_price', ascending=False).head(5)

# 4. Display the results
display(top_5_products[['product_id', 'product_name', 'category', 'total_price']])


# ================== Notebook code cell 83 ==================
# 1. Compute order-level metrics first
city_order_summary = orders_clean.groupby(['order_id', 'city']).agg(total_value=('total_price', 'sum')).reset_index()

# 2. Compute city-level aggregates: Total Revenue, Total Orders, and AOV
city_performance = city_order_summary.groupby('city').agg(
    total_revenue=('total_value', 'sum'),
    total_orders=('order_id', 'count'),
    average_order_value=('total_value', 'mean')
).reset_index()

# 3. Sort by total revenue to view the top performers
display(city_performance.sort_values(by='total_revenue', ascending=False))


# ================== Notebook code cell 86 ==================
# 1. Merge orders with product details to get categories
orders_with_cat = pd.merge(orders_clean, products, on='product_id', how='left')

# 2. Get unique order status per category and order_id
# (Since an order can have multiple items of the same category, we look at the order level status for each category present in it)
category_orders = orders_with_cat.groupby(['order_id', 'category']).agg(status=('status', 'first')).reset_index()

# 3. Calculate cancellation rate by category
category_stats = category_orders.groupby('category').agg(
    total_orders=('order_id', 'count'),
    cancelled_orders=('status', lambda x: (x == 'CANCELLED').sum())
).reset_index()

category_stats['cancellation_rate (%)'] = (category_stats['cancelled_orders'] / category_stats['total_orders']) * 100

# 4. Calculate overall benchmark cancellation rate at order-level
overall_cancelled_rate = (orders_clean.groupby('order_id')['status'].first() == 'CANCELLED').mean() * 100

category_stats['diff_from_average (%)'] = category_stats['cancellation_rate (%)'] - overall_cancelled_rate

print(f"Overall Platform Order Cancellation Rate: {overall_cancelled_rate:.2f}%")
display(category_stats.sort_values(by='cancellation_rate (%)', ascending=False))


# ================== Notebook code cell 89 ==================
# 1. Start with our order-level summary dataset
order_level = orders_clean.groupby('order_id').agg(
    customer_id=('customer_id', 'first'),
    total_value=('total_price', 'sum')
).reset_index()

# 2. Merge with customers dataset to bring in the membership plan (Plus/Free)
order_with_plan = pd.merge(order_level, customers, on='customer_id', how='left')

# 3. Calculate metrics per plan: total revenue, total orders, and average order value (AOV)
plan_metrics = order_with_plan.groupby('plan').agg(
    total_revenue=('total_value', 'sum'),
    total_orders=('order_id', 'count'),
    average_order_value=('total_value', 'mean'),
    unique_customers=('customer_id', 'nunique')
).reset_index()

# 4. Calculate secondary metrics: order frequency (orders per customer) and revenue share
total_platform_revenue = plan_metrics['total_revenue'].sum()
plan_metrics['revenue_share (%)'] = (plan_metrics['total_revenue'] / total_platform_revenue) * 100
plan_metrics['orders_per_customer'] = plan_metrics['total_orders'] / plan_metrics['unique_customers']

# Display the structured summary
display(plan_metrics[['plan', 'unique_customers', 'total_orders', 'orders_per_customer', 'average_order_value', 'total_revenue', 'revenue_share (%)']])


# ================== Notebook code cell 92 ==================
# 1. Aggregate ratings at the order level (since ratings are provided per order)
order_ratings = orders_clean.groupby('order_id').agg(
    city=('city', 'first'),
    rating=('rating', 'first')
).reset_index()

# 2. Compute the total number of orders and average rating per city
city_experience = order_ratings.groupby('city').agg(
    total_orders=('order_id', 'count'),
    average_rating=('rating', 'mean')
).reset_index()

# 3. Filter for large cities (more than 1,500 orders) with average rating < 4.0
large_cities_low_rating = city_experience[
    (city_experience['total_orders'] > 1500) &
    (city_experience['average_rating'] < 4.0)
].sort_values(by='average_rating')

# Display overall city experience metrics for context
display(city_experience.sort_values(by='total_orders', ascending=False))
print("\n--- Large Cities (>1,500 orders) with Average Rating < 4.0 ---")
display(large_cities_low_rating)


# ================== Notebook code cell 95 ==================
# 1. Start by aggregating to the order level
order_deliveries = orders_clean.groupby('order_id').agg(
    city=('city', 'first'),
    delivery_mins=('delivery_mins', 'first'),
    status=('status', 'first')
).reset_index()

# 2. Filter for delivered orders with non-null delivery times
delivered_orders = order_deliveries[
    (order_deliveries['status'] == 'DELIVERED') &
    (order_deliveries['delivery_mins'].notna())
].copy()

# 3. Create a boolean flag indicating if delivery took longer than 30 minutes
delivered_orders['long_delivery'] = delivered_orders['delivery_mins'] > 30

# 4. Compute aggregate stats per city
city_delivery_performance = delivered_orders.groupby('city').agg(
    total_deliveries=('order_id', 'count'),
    long_deliveries=('long_delivery', 'sum')
).reset_index()

city_delivery_performance['long_delivery_share (%)'] = (city_delivery_performance['long_deliveries'] / city_delivery_performance['total_deliveries']) * 100

# Display sorted results
display(city_delivery_performance.sort_values(by='long_delivery_share (%)', ascending=False))


# ================== Notebook code cell 98 ==================
import pandas as pd

# 1. Start by loading the standardized orders dataset
orders_clean = pd.read_csv('orders_clean.csv')

# 2. Convert order_timestamp back to datetime to reliably extract months
orders_clean['order_timestamp'] = pd.to_datetime(orders_clean['order_timestamp'])
orders_clean['order_month'] = orders_clean['order_timestamp'].dt.to_period('M').astype(str)

# 3. Aggregate total revenue per city per month
# Note: We sum 'total_price' from raw item rows as revenue represents total actual payments
monthly_city_revenue = orders_clean.groupby(['order_month', 'city'])['total_price'].sum().reset_index()

# 4. Pivot the results to easily read trends chronologically
revenue_pivot = monthly_city_revenue.pivot(index='order_month', columns='city', values='total_price').fillna(0)

print("--- Monthly Revenue by City (₹) ---")
display(revenue_pivot.round(2))


# ================== Notebook code cell 101 ==================
# 1. Load clean orders data
orders_clean = pd.read_csv('orders_clean.csv')
orders_clean['order_timestamp'] = pd.to_datetime(orders_clean['order_timestamp'])

# 2. Define masks for Year 1 and Year 2
year1_mask = (orders_clean['order_timestamp'] >= '2024-06-01') & (orders_clean['order_timestamp'] <= '2025-05-31 23:59:59')
year2_mask = (orders_clean['order_timestamp'] >= '2025-06-01') & (orders_clean['order_timestamp'] <= '2026-05-31 23:59:59')

# 3. Compute revenue per city for each period
rev_y1 = orders_clean[year1_mask].groupby('city')['total_price'].sum().rename('Year 1 Revenue')
rev_y2 = orders_clean[year2_mask].groupby('city')['total_price'].sum().rename('Year 2 Revenue')

# 4. Merge and calculate YoY growth rate
yoy_growth = pd.concat([rev_y1, rev_y2], axis=1)
yoy_growth['YoY Growth (₹)'] = yoy_growth['Year 2 Revenue'] - yoy_growth['Year 1 Revenue']
yoy_growth['YoY Growth (%)'] = (yoy_growth['YoY Growth (₹)'] / yoy_growth['Year 1 Revenue']) * 100

print("--- Year-over-Year City Growth ---")
display(yoy_growth.round(2).sort_values(by='YoY Growth (%)', ascending=False))


# ================== Notebook code cell 104 ==================
# 1. Merge orders with products to get category
orders_with_products = pd.merge(orders_clean, products, on='product_id', how='left')

# 2. Calculate total revenue by city and category
city_category_revenue = orders_with_products.groupby(['city', 'category'])['total_price'].sum().reset_index()

# 3. Calculate revenue share (%) within each city
city_total_revenue = city_category_revenue.groupby('city')['total_price'].transform('sum')
city_category_revenue['revenue_share (%)'] = (city_category_revenue['total_price'] / city_total_revenue * 100).round(2)

# 4. Pivot the results to easily read the splits
revenue_split_pivot = city_category_revenue.pivot(index='category', columns='city', values='revenue_share (%)')

print("--- Category Revenue Share (%) by City ---")
display(revenue_split_pivot)

# 5. Identify the leading category in each city
idx_leading = city_category_revenue.groupby('city')['total_price'].idxmax()
leading_categories = city_category_revenue.loc[idx_leading, ['city', 'category', 'total_price', 'revenue_share (%)']].sort_values(by='total_price', ascending=False)

print("\n--- Leading Category in Each City ---")
display(leading_categories.reset_index(drop=True))


# ================== Notebook code cell 107 ==================
# 1. Extract unique orders with their pre-calculated order_hour
order_time_df = orders_clean.groupby('order_id')['order_hour'].first().reset_index()

# 2. Map into the four required slots
def categorize_slot(hour):
    if 0 <= hour <= 5:
        return 'Night'
    elif 6 <= hour <= 11:
        return 'Morning'
    elif 12 <= hour <= 16:
        return 'Afternoon'
    elif 17 <= hour <= 23:
        return 'Evening'
    return 'Unknown'

order_time_df['time_slot'] = order_time_df['order_hour'].map(categorize_slot)

# 3. Compute distribution
timing_summary_optimized = pd.DataFrame({
    'Order Count': order_time_df['time_slot'].value_counts(),
    'Share (%)': (order_time_df['time_slot'].value_counts() / len(order_time_df) * 100).round(2)
}).reindex(['Night', 'Morning', 'Afternoon', 'Evening'])

display(timing_summary_optimized)


# ================== Notebook code cell 110 ==================
# 1. Calculate total spend per customer over the two years
customer_spend = orders_clean.groupby('customer_id')['total_price'].sum().reset_index()

# 2. Define customer segments based on spend thresholds
def segment_customer(spend):
    if spend <= 2000:
        return 'Low'
    elif spend <= 5000:
        return 'Mid'
    elif spend <= 10000:
        return 'High'
    else:
        return 'VIP'

customer_spend['segment'] = customer_spend['total_price'].map(segment_customer)

# 3. Aggregate customer counts and total revenue per segment
segment_summary = customer_spend.groupby('segment').agg(
    customer_count=('customer_id', 'count'),
    total_revenue=('total_price', 'sum')
).reset_index()

# 4. Calculate shares
total_rev = segment_summary['total_revenue'].sum()
total_cust = segment_summary['customer_count'].sum()

segment_summary['customer_share (%)'] = (segment_summary['customer_count'] / total_cust * 100).round(2)
segment_summary['revenue_share (%)'] = (segment_summary['total_revenue'] / total_rev * 100).round(2)

# Sort by category tiers naturally
segment_summary['segment'] = pd.Categorical(segment_summary['segment'], categories=['Low', 'Mid', 'High', 'VIP'], ordered=True)
segment_summary = segment_summary.sort_values('segment').reset_index(drop=True)

print("--- Customer Segmentation Summary ---")
display(segment_summary)


# ================== Notebook code cell 113 ==================
# 1. Identify inactive customers who registered but placed 0 orders
all_customers = set(customers['customer_id'])
active_cust_ids = set(orders_clean['customer_id'].unique())
inactive_cust_ids = all_customers - active_cust_ids
inactive_customers = customers[customers['customer_id'].isin(inactive_cust_ids)].copy()

# 2. Print count statistics
print(f"Total registered customers: {len(customers)}")
print(f"Inactive customers (0 orders): {len(inactive_customers)}")
print(f"Share of inactive customers: {len(inactive_customers) / len(customers) * 100:.2f}%")

# 3. Analyze signup years
print("\nSignup distribution of inactive customers by year:")
print(inactive_customers['signup_date'].dt.year.value_counts().sort_index())

# 4. Display most recent registrations
print("\nMost recent signup dates of inactive customers:")
display(inactive_customers.sort_values(by='signup_date', ascending=False).head(10))


# ================== Notebook code cell 117 ==================
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure we use a clean plot style
sns.set_theme(style="whitegrid")

# 1. Prepare data by resetting index of our pivoted monthly revenue table
plot_data = revenue_pivot.copy()

# 2. Create the line plot
plt.figure(figsize=(14, 7))
for city in plot_data.columns:
    plt.plot(plot_data.index, plot_data[city], marker='o', linewidth=2, label=city)

# 3. Customise chart aesthetics
plt.title("Monthly Revenue Trends by City (Jun 2024 - May 2026)", fontsize=16, fontweight='bold', pad=15)
plt.xlabel("Order Month (YYYY-MM)", fontsize=12, labelpad=10)
plt.ylabel("Revenue in ₹", fontsize=12, labelpad=10)
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))
plt.legend(title="City", fontsize=10, title_fontsize=11, loc='upper left')
plt.tight_layout()

# 4. Display the chart
plt.show()


# ================== Notebook code cell 120 ==================
# 1. Aggregate order details directly from existing orders_clean variable
order_values = orders_clean.groupby('order_id').agg(
    customer_id=('customer_id', 'first'),
    city=('city', 'first'),
    total_value=('total_price', 'sum')
).reset_index()

# 2. Merge with existing customers to get the membership plan
order_with_plan = pd.merge(order_values, customers[['customer_id', 'plan']], on='customer_id', how='left')

# 3. Calculate Average Order Value (AOV) by City and Membership Plan
comparison_df = order_with_plan.groupby(['city', 'plan'])['total_value'].mean().reset_index()

# 4. Generate the grouped bar chart
plt.figure(figsize=(12, 6))
sns.set_theme(style="whitegrid")

ax = sns.barplot(
    data=comparison_df,
    x='city',
    y='total_value',
    hue='plan',
    palette={'Free': '#A8DADC', 'Plus': '#1D3557'}
)

# 5. Format chart aesthetics
plt.title("Average Order Value (AOV) Comparison: Plus vs. Free Members by City", fontsize=15, fontweight='bold', pad=15)
plt.xlabel("City", fontsize=12, labelpad=10)
plt.ylabel("Average Spend per Order (₹)", fontsize=12, labelpad=10)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))
plt.legend(title="Membership Plan", loc='lower right', frameon=True)

# Annotate the values on top of bars
for p in ax.patches:
    if p.get_height() > 0:
        ax.annotate(
            f'₹{p.get_height():.0f}',
            (p.get_x() + p.get_width() / 2., p.get_height() - 50),
            ha='center', va='center',
            xytext=(0, 0),
            textcoords='offset points',
            fontsize=10,
            color='white',
            fontweight='bold'
        )

plt.tight_layout()
plt.show()


# ================== Notebook code cell 123 ==================
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 1. Prepare data by joining clean orders with product metadata to get categories
order_items_with_cat = pd.merge(orders_clean, products[['product_id', 'category']], on='product_id', how='left')

# 2. Set up the plotting style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(14, 7))

# 3. Create a boxplot to display distribution and outliers
ax = sns.boxplot(
    data=order_items_with_cat,
    x='category',
    y='total_price',
    palette="Set3",
    flierprops=dict(marker='o', markerfacecolor='crimson', markersize=4, markeredgecolor='none', alpha=0.5)
)

# 4. Customise labels and formatting
plt.title("Product-Row Transaction Value Distribution by Category", fontsize=15, fontweight='bold', pad=15)
plt.xlabel("Product Category", fontsize=12, labelpad=10)
plt.ylabel("Row Transaction Value (₹)", fontsize=12, labelpad=10)
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x:,.0f}'))

plt.tight_layout()
plt.show()


# ================== Notebook code cell 126 ==================
# 1. Aggregate order-level metrics
order_metrics = orders_clean.groupby('order_id').agg(
    order_value=('total_price', 'sum'),
    num_items=('qty', 'sum'),
    delivery_time=('delivery_mins', 'first'),
    rating=('rating', 'first')
).dropna() # Remove cancelled/non-delivered orders with missing delivery times/ratings

# 2. Compute correlation matrix
corr_matrix = order_metrics.corr()

# 3. Plot correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1, square=True, cbar_kws={'label': 'Correlation Coefficient'})
plt.title("Correlation Between Key Business Metrics", fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.show()
