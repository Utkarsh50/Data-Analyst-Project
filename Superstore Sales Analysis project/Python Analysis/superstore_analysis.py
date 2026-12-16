from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_DIR / "Dataset" / "Sample - Superstore.csv"
CHART_DIR = PROJECT_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

def load_and_clean_data(path=DATA_PATH):
    df = pd.read_csv(path, encoding="windows-1252")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
    df["Product Name"] = df["Product Name"].str.strip()
    df["Postal Code"] = df["Postal Code"].astype("Int64").astype(str).str.zfill(5)
    df["year"] = df["Order Date"].dt.year
    df["month"] = df["Order Date"].dt.month
    df["month_name"] = df["Order Date"].dt.month_name()
    df["band"] = np.select(
        [df["Discount"].eq(0),
         df["Discount"].between(0, 0.2, inclusive="right"),
         df["Discount"].ge(0.3)],
        ["Full price", "10-20% off", "30%+ off"],
        default="Other",
    )
    return df

def margin_summary(data, group_col):
    result = data.groupby(group_col).agg(
        sales=("Sales", "sum"),
        profit=("Profit", "sum"),
        order_lines=("Profit", "size"),
    )
    result["margin_pct"] = result["profit"] / result["sales"] * 100
    return result

def main():
    df = load_and_clean_data()
    print("Dataset shape:", df.shape)
    print("Missing values:", df.isna().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())
    print("Ship dates before order dates:", (df["Ship Date"] < df["Order Date"]).sum())

    category = df.groupby("Category").agg(
        orders=("Order ID", "nunique"),
        sales=("Sales", "sum"),
        profit=("Profit", "sum"),
    )
    category["margin_pct"] = category["profit"] / category["sales"] * 100
    print("\nCategory performance\n", category.round(1))

    discount = margin_summary(df, "Discount")
    print("\nMargin by discount\n", discount.round(1))
    heavy = df[df["Discount"] >= 0.30]
    print("\n30%+ discount lines:", len(heavy))
    print("30%+ discount sales:", round(heavy["Sales"].sum(), 2))
    print("30%+ discount profit:", round(heavy["Profit"].sum(), 2))

    full = margin_summary(df[df["Discount"] == 0], "Sub-Category")
    heavy_sub = margin_summary(heavy, "Sub-Category")
    comparison = pd.DataFrame({
        "Full-price margin (%)": full["margin_pct"],
        "30%+ margin (%)": heavy_sub["margin_pct"],
        "30%+ order lines": heavy_sub["order_lines"],
        "30%+ profit": heavy_sub["profit"],
    })
    print("\nSub-category discount comparison\n", comparison.sort_values("30%+ profit").round(1))

    mid = margin_summary(
        df[(df["Discount"] > 0) & (df["Discount"] <= 0.20)],
        "Sub-Category",
    )
    print("\n10–20% discount margins for selected sub-categories\n",
          mid.loc[["Tables", "Storage", "Supplies"], ["margin_pct", "order_lines"]].round(1))

    quantity = df.groupby("band")["Quantity"].agg(["count", "mean"])
    print("\nAverage units by discount band\n", quantity.round(2))

    yearly = df.groupby("year").agg(
        sales=("Sales", "sum"),
        profit=("Profit", "sum"),
        orders=("Order ID", "nunique"),
    )
    yearly["margin_pct"] = yearly["profit"] / yearly["sales"] * 100
    yearly["average_order_value"] = yearly["sales"] / yearly["orders"]
    yearly["sales_growth_pct"] = yearly["sales"].pct_change() * 100
    print("\nYearly performance\n", yearly.round(1))

    # Chart 1: profit margin by discount level
    colors = ["seagreen" if value >= 0 else "firebrick"
              for value in discount["margin_pct"]]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(discount.index.astype(str), discount["margin_pct"], color=colors)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set(title="Discount levels of 30% or more are loss-making",
           xlabel="Discount level", ylabel="Profit margin (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "01_margin_by_discount.png", dpi=160)
    plt.show()

    # Chart 2: full-price vs heavily discounted margins by sub-category
    plot_data = comparison.dropna(subset=["Full-price margin (%)", "30%+ margin (%)"])
    plot_data = plot_data.sort_values("30%+ profit")
    ax = plot_data[["Full-price margin (%)", "30%+ margin (%)"]].plot(
        kind="bar", figsize=(12, 6)
    )
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set(title="Sub-category margins: full price vs 30%+ discount",
           xlabel="Sub-category", ylabel="Profit margin (%)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "02_subcategory_discount_comparison.png", dpi=160)
    plt.show()

    # Chart 3: yearly sales by category
    category_yearly = df.groupby(["year", "Category"])["Sales"].sum().unstack()
    ax = category_yearly.plot(marker="o", figsize=(10, 5))
    ax.set(title="Yearly sales by category", xlabel="Year", ylabel="Sales ($)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "03_yearly_sales_by_category.png", dpi=160)
    plt.show()

    # Chart 4: monthly sales by year
    monthly = (df.set_index("Order Date").resample("ME")["Sales"].sum().rename("sales").to_frame())
    monthly["year"] = monthly.index.year
    monthly["month"] = monthly.index.month
    pivot = monthly.pivot(index="month", columns="year", values="sales")
    ax = pivot.plot(marker="o", figsize=(12, 6))
    ax.set(title="Sales peak in September, November and December",
           xlabel="Month", ylabel="Monthly sales ($)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    plt.tight_layout()
    plt.savefig(CHART_DIR / "04_monthly_sales_seasonality.png", dpi=160)
    plt.show()

    print("\nAnalysis complete. Charts saved to:", CHART_DIR)

if __name__ == "__main__":
    main()
