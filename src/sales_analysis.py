import os
import numpy as np
import pandas as pd


# -----------------------------------
# 1. FILE PATHS
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "data", "processed", "online_retail_cleaned.csv"
)

REPORT_DIR = os.path.join(
    BASE_DIR, "reports"
)


# -----------------------------------
# 2. SALES ANALYSIS FUNCTION 
# -----------------------------------

def sales_analysis():

    os.makedirs(REPORT_DIR, exist_ok=True)

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            "Cleaned CSV not found. Run data cleaning first."
        )

    df = pd.read_csv(INPUT_FILE)

    # Convert InvoiceDate into datetime format
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    )

    # Calculate revenue for each transaction line
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    print("\nDataset Preview:")
    print(df.head())


    # -----------------------------------
    # 3. OVERALL SALES PERFORMANCE
    # -----------------------------------

    total_revenue = np.sum(df["Revenue"])

    total_units_sold = np.sum(df["Quantity"])

    average_line_revenue = np.mean(df["Revenue"])

    total_orders = df["InvoiceNo"].nunique()

    # Calculate revenue for each invoice
    invoice_sales = (
        df.groupby("InvoiceNo")["Revenue"].sum()
    )

    # Average Order Value
    average_order_value = (
        np.mean(invoice_sales) if total_orders else 0
    )

    print("\n--- Overall Sales Performance ---")

    print(f"Total Revenue: {total_revenue:.2f}")
    print(f"Total Units Sold: {total_units_sold}")
    print(f"Average Line Revenue: {average_line_revenue:.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Average Order Value: {average_order_value:.2f}")

    summary = pd.DataFrame({
        "Metric": [
            "Total Revenue",
            "Total Units Sold",
            "Total Orders",
            "Average Line Revenue",
            "Average Order Value"
        ],
        "Value": [
            total_revenue,
            total_units_sold,
            total_orders,
            average_line_revenue,
            average_order_value
        ]
    })

    summary.to_csv(
        os.path.join(REPORT_DIR, "sales_summary.csv"),
        index=False
    )


    # -----------------------------------
    # 4. MONTHLY SALES TRENDS
    # -----------------------------------

    df["Month"] = (
        df["InvoiceDate"].dt.to_period("M").astype(str)
    )

    monthly_sales = (
        df.groupby("Month")
        .agg(
            Total_Revenue=("Revenue", "sum"),
            Units_Sold=("Quantity", "sum"),
            Total_Orders=("InvoiceNo", "nunique"),
            Average_Line_Revenue=("Revenue", "mean")
        )
        .reset_index()
        .sort_values("Month")
    )

    monthly_sales["Average_Order_Value"] = (
        monthly_sales["Total_Revenue"] /
        monthly_sales["Total_Orders"].replace(0, np.nan)
    )

    print("\n--- Monthly Sales Trends ---")
    print(monthly_sales.to_string(index=False))

    monthly_sales.to_csv(
        os.path.join(REPORT_DIR, "monthly_sales.csv"),
        index=False
    )


    # -----------------------------------
    # 5. TOP-SELLING PRODUCTS
    # -----------------------------------

    product_sales = (
        df.groupby(["StockCode", "Description"])
        .agg(
            Units_Sold=("Quantity", "sum"),
            Total_Revenue=("Revenue", "sum"),
            Total_Orders=("InvoiceNo", "nunique")
        )
        .reset_index()
    )

    # Sort by revenue
    top_products = product_sales.sort_values(
        "Total_Revenue",
        ascending=False
    )

    print("\n--- Top 10 Products by Revenue ---")
    print(top_products.head(10).to_string(index=False))

    top_products.to_csv(
        os.path.join(REPORT_DIR, "product_performance.csv"),
        index=False
    )


    # -----------------------------------
    # 6. COUNTRY-WISE SALES
    # -----------------------------------

    country_sales = (
        df.groupby("Country")
        .agg(
            Total_Revenue=("Revenue", "sum"),
            Units_Sold=("Quantity", "sum"),
            Total_Orders=("InvoiceNo", "nunique"),
            Average_Line_Revenue=("Revenue", "mean")
        )
        .reset_index()
        .sort_values("Total_Revenue", ascending=False)
    )

    print("\n--- Top 10 Countries by Revenue ---")
    print(country_sales.head(10).to_string(index=False))

    country_sales.to_csv(
        os.path.join(REPORT_DIR, "country_sales.csv"),
        index=False
    )


    # -----------------------------------
    # 7. PIVOT TABLE
    # MONTHLY SALES BY COUNTRY
    # -----------------------------------

    monthly_country_pivot = pd.pivot_table(
        df,
        values="Revenue",
        index="Month",
        columns="Country",
        aggfunc="sum",
        fill_value=0
    )

    print("\n--- Monthly Revenue by Country ---")
    print(monthly_country_pivot)

    monthly_country_pivot.to_csv(
        os.path.join(REPORT_DIR, "monthly_country_sales.csv")
    )


    # -----------------------------------
    # 8. COMPLETED
    # -----------------------------------

    print("\nSales analysis completed successfully!")
    print("Reports saved in:", REPORT_DIR)


# -----------------------------------
# 9. RUN FILE DIRECTLY
# -----------------------------------

if __name__ == "__main__":
    sales_analysis()
