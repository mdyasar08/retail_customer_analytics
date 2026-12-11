<<<<<<< HEAD
# retail_customer_analytics
=======

# Retail Sales & Customer Behavior Analytics

## Project Overview

This project analyzes historical online retail transactions
using Python, NumPy, and Pandas.

The goal is to understand sales performance, identify
top-selling products, analyze monthly revenue trends,
and compare sales across different countries.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Structure

retail_customer_analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── __init__.py
│   ├── data_cleaning.py
│   └── sales_analysis.py
│
├── reports/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

## Dataset

Source: UCI Machine Learning Repository
Dataset: Online Retail

The dataset contains transaction records from an
online retail business.

## Features

### Stage 1: Data Cleaning
- Load the original Excel dataset.
- Remove duplicate records.
- Handle missing values.
- Convert columns into correct data types.
- Remove cancelled invoices and invalid sales lines.

### Stage 2: Sales Performance Analysis
- Calculate total revenue.
- Calculate total units sold.
- Calculate average order value.
- Analyze monthly sales trends.
- Identify top-selling products.
- Compare country-wise sales.
- Create a monthly revenue by country pivot table.

## Installation

Clone or download this repository.

Create a virtual environment:

python -m venv .venv

Install the required libraries:

python -m pip install -r requirements.txt

Place the downloaded Online Retail.xlsx file inside:

data/raw/

## Run the Project

Run the following command from the project root:

python main.py

## Output Reports

The project generates:

- sales_summary.csv
- monthly_sales.csv
- product_performance.csv
- country_sales.csv
- monthly_country_sales.csv

All reports are saved in the reports folder.

## Learning Objectives

- Data cleaning using Pandas.
- Numerical analysis using NumPy.
- Grouping and aggregation.
- Pivot table analysis.
- Date-based sales analysis.
- Understanding business performance using data.

## Future Improvements

- Customer behavior analysis.
- RFM customer segmentation.
- Data visualization using Matplotlib and Seaborn.
- Business insights and recommendations.
>>>>>>> fbfd3b7 (Initial project upload)
