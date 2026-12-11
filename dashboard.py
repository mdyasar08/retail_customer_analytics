import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter


# -----------------------------------------
# 1. FILE PATHS
# -----------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "online_retail_cleaned.csv"
)
# This creates the complete path to your cleaned CSV file.

REPORT_DIR = os.path.join(
    BASE_DIR,
    "reports"
)

os.makedirs(REPORT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    REPORT_DIR,
    "sales_dashboard.png"
)

# Check file location
print("Project folder:", BASE_DIR)
print("CSV location:", INPUT_FILE)
print("CSV exists:", os.path.exists(INPUT_FILE))


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

if not os.path.exists(INPUT_FILE):
    raise FileNotFoundError(
        "Cleaned dataset not found. Run main.py first."
    )

df = pd.read_csv(INPUT_FILE)

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "InvoiceNo",
        "InvoiceDate",
        "Quantity",
        "UnitPrice",
        "Country"
    ]
)


# --------------------------------------------------
# 3. CALCULATE REVENUE
# --------------------------------------------------

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df["Month"] = (
    df["InvoiceDate"]
    .dt.to_period("M")
    .astype(str)
)


# --------------------------------------------------
# 4. OVERALL SALES PERFORMANCE
# --------------------------------------------------

total_revenue = np.sum(df["Revenue"])

total_units_sold = np.sum(df["Quantity"])

total_orders = df["InvoiceNo"].nunique()

average_line_revenue = np.mean(df["Revenue"])

invoice_sales = (
    df.groupby("InvoiceNo")["Revenue"].sum()
)

average_order_value = (
    np.mean(invoice_sales) if total_orders else 0
)


# --------------------------------------------------
# 5. MONTHLY SALES ANALYSIS
# --------------------------------------------------

monthly_sales = (
    df.groupby("Month")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Units_Sold=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Month")
)


# --------------------------------------------------
# 6. PRODUCT SALES ANALYSIS
# --------------------------------------------------

product_sales = (
    df.groupby(["StockCode", "Description"])
    .agg(
        Units_Sold=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
)

top_products = (
    product_sales
    .sort_values("Total_Revenue", ascending=False)
    .head(10)
    .sort_values("Total_Revenue")
)


# --------------------------------------------------
# 7. COUNTRY-WISE SALES
# --------------------------------------------------

country_sales = (
    df.groupby("Country")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Units_Sold=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

top_countries = country_sales.head(10).copy()


# --------------------------------------------------
# 8. MONTHLY COUNTRY PIVOT TABLE
# --------------------------------------------------

monthly_country_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Month",
    columns="Country",
    aggfunc="sum",
    fill_value=0
)

top_country_names = top_countries["Country"].tolist()

heatmap_data = monthly_country_pivot[
    top_country_names
]


# --------------------------------------------------
# 9. SAVE CSV REPORTS
# --------------------------------------------------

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

monthly_sales.to_csv(
    os.path.join(REPORT_DIR, "monthly_sales.csv"),
    index=False
)

product_sales.sort_values(
    "Total_Revenue",
    ascending=False
).to_csv(
    os.path.join(REPORT_DIR, "product_performance.csv"),
    index=False
)

country_sales.to_csv(
    os.path.join(REPORT_DIR, "country_sales.csv"),
    index=False
)

monthly_country_pivot.to_csv(
    os.path.join(REPORT_DIR, "monthly_country_sales.csv")
)


# --------------------------------------------------
# 10. DASHBOARD DESIGN (ZERO-OVERLAP 2x2 LAYOUT)
# --------------------------------------------------

sns.set_theme(
    style="whitegrid",
    context="notebook"
)

# Taller canvas (24x18) gives generous vertical room for rotated dates & titles
fig = plt.figure(figsize=(24, 18), facecolor="white")

# 5 rows: [Header, KPI Cards, Chart Row 1, Chart Row 2, Footer]
gs = fig.add_gridspec(
    nrows=5,
    ncols=2,
    height_ratios=[0.45, 0.70, 2.5, 2.5, 0.25],
    hspace=0.68,
    wspace=0.38,
    top=0.96,
    bottom=0.04,
    left=0.08,
    right=0.96
)


# --------------------------------------------------
# 11. HEADER SECTION (DEDICATED ROW 0)
# --------------------------------------------------

ax_header = fig.add_subplot(gs[0, :])
ax_header.axis("off")

ax_header.text(
    0.5,
    0.72,
    "RETAIL SALES ANALYTICS DASHBOARD",
    ha="center",
    va="center",
    fontsize=24,
    fontweight="bold",
    color="#1a202c",
    transform=ax_header.transAxes
)

ax_header.text(
    0.5,
    0.18,
    "Overall Performance   |   Top Products   |   Country Breakdown   |   Monthly Trends",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#4a5568",
    transform=ax_header.transAxes
)


# --------------------------------------------------
# 12. KPI SECTION (DEDICATED ROW 1)
# --------------------------------------------------

ax_kpi = fig.add_subplot(gs[1, :])
ax_kpi.axis("off")

kpis = [
    ("TOTAL REVENUE", f"${total_revenue:,.2f}"),
    ("UNITS SOLD", f"{total_units_sold:,.0f}"),
    ("TOTAL ORDERS", f"{total_orders:,}"),
    ("AVERAGE ORDER VALUE", f"${average_order_value:,.2f}")
]

#label("TOTAL REVENUE","UNITS SOLD",..) & value(f"${total_revenue:,.2f}",f"{total_units_sold:,.0f}",..)

for i, (label, value) in enumerate(kpis):
    x = (i + 0.5) / 4

    ax_kpi.text(
        x,
        0.50,
        f"{label}\n\n{value}",
        ha="center", #horizontal alugnment 
        va="center", #vertical alignment 
        fontsize=12,
        fontweight="bold",
        color="#fdfdfd",
        transform=ax_kpi.transAxes, #Uses relative axis coordinates
        bbox=dict( #Creates a box around the text (backgroundbox = bbox)
            boxstyle="round,pad=0.85,rounding_size=0.15",
            facecolor="#E83108",
            edgecolor="#05090e",
            linewidth=1.5
        )
    )


# --------------------------------------------------
# 13. ROW 2, COL 1: MONTHLY REVENUE TREND
# --------------------------------------------------

ax1 = fig.add_subplot(gs[2, 0])

sns.lineplot(
    data=monthly_sales,
    x="Month",
    y="Total_Revenue",
    marker="o",
    linewidth=2.5,
    markersize=7,
    color="#2b6cb0",
    ax=ax1
)

ax1.set_title(
    "MONTHLY REVENUE TREND",
    fontsize=14,
    fontweight="bold",
    pad=14,
    color="#1a202c"
)
ax1.set_xlabel("Month", fontsize=11, labelpad=10)
ax1.set_ylabel("Total Revenue", fontsize=11, labelpad=10)
ax1.tick_params(axis="x", rotation=45, labelsize=9.5)
ax1.tick_params(axis="y", labelsize=9.5)
ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:,.0f}"))
sns.despine(ax=ax1) #Removes some unnecessary chart borders to give the chart a cleaner appearance.


# --------------------------------------------------
# 14. ROW 2, COL 2: TOP 10 PRODUCTS
# --------------------------------------------------

ax2 = fig.add_subplot(gs[2, 1])

top_products_plot = top_products.copy()
top_products_plot["Short_Desc"] = top_products_plot["Description"].apply(
    lambda s: s[:25] + "..." if len(str(s)) > 25 else str(s)
)

sns.barplot(
    data=top_products_plot,
    x="Total_Revenue",
    y="Short_Desc",
    color="#3182ce",
    ax=ax2
)

ax2.set_title(
    "TOP 10 PRODUCTS BY REVENUE",
    fontsize=14,
    fontweight="bold",
    pad=14,
    color="#1a202c"
)

ax2.set_xlabel("Total Revenue", fontsize=11, labelpad=10)
ax2.set_ylabel("", fontsize=11)
ax2.tick_params(axis="y", labelsize=9.5)
ax2.tick_params(axis="x", labelsize=9.5)
ax2.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:,.0f}"))

ax2.set_xlim(0, top_products_plot["Total_Revenue"].max() * 1.18)

for container in ax2.containers:
    ax2.bar_label(
        container,
        fmt="%.0f",
        padding=5,
        fontsize=8.5,
        color="#2d3748"
    )
sns.despine(ax=ax2)


# --------------------------------------------------
# 15. ROW 3, COL 1: TOP 10 COUNTRIES
# --------------------------------------------------

ax3 = fig.add_subplot(gs[3, 0])

sns.barplot(
    data=top_countries.sort_values("Total_Revenue"),
    x="Total_Revenue",
    y="Country",
    color="#2c7a7b",
    ax=ax3
)

ax3.set_xscale("log") #A logarithmic scale makes differences across a wide range of values easier to compare visually.

ax3.set_title(
    "TOP 10 COUNTRIES BY REVENUE (LOG SCALE)",
    fontsize=14,
    fontweight="bold",
    pad=14,
    color="#1a202c"
)
ax3.set_xlabel("Total Revenue (log scale)", fontsize=11, labelpad=10)
ax3.set_ylabel("", fontsize=11)
ax3.tick_params(axis="y", labelsize=10)
ax3.tick_params(axis="x", labelsize=9.5)
ax3.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:,.0f}"))
sns.despine(ax=ax3)


# --------------------------------------------------
# 16. ROW 3, COL 2: MONTHLY REVENUE HEATMAP
# --------------------------------------------------

ax4 = fig.add_subplot(gs[3, 1])

sns.heatmap(
    heatmap_data.T,
    cmap="YlGnBu",
    linewidths=0.5,
    linecolor="white",
    cbar_kws={
        "label": "Revenue",
        "shrink": 0.85,
        "format": FuncFormatter(lambda x, pos: f"{x:,.0f}")
    },
    ax=ax4
)

ax4.set_title(
    "MONTHLY REVENUE BY TOP 10 COUNTRIES",
    fontsize=14,
    fontweight="bold",
    pad=14,
    color="#1a202c"
)
ax4.set_xlabel("Month", fontsize=11, labelpad=10)
ax4.set_ylabel("", fontsize=11)
ax4.tick_params(axis="x", rotation=45, labelsize=9.5)
ax4.tick_params(axis="y", rotation=0, labelsize=10)


# --------------------------------------------------
# 17. FOOTER SECTION (DEDICATED ROW 4)
# --------------------------------------------------

ax_footer = fig.add_subplot(gs[4, :])
ax_footer.axis("off")
# Creates a full-width footer section and hides its axes.

ax_footer.text(
    0.5,
    0.2,
    "Data Analysis: Python | NumPy | Pandas | Matplotlib | Seaborn",
    ha="center",
    va="center",
    fontsize=20,
    color="#00040A",
    transform=ax_footer.transAxes
) 


# --------------------------------------------------
# 18. SAVE & OPEN HIGH-RES IMAGE
# --------------------------------------------------

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.close(fig)

print("\nDashboard created successfully!")
print("Dashboard saved at:", OUTPUT_FILE)

# Automatically open the saved PNG in Windows Photos instead of squished plt.show()
os.startfile(OUTPUT_FILE)