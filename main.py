# import matplotlib.pyplot as plt 
# import seaborn as sns 
# import pandas as pd 
# import numpy as np

# # df = pd.read_csv("data/raw_data/Online_Retail.csv")
# # print(df.head())

# # print("Missing values before cleaning:")
# # print(df.isna().sum())

# # cleaned_data = df.dropna()
# # cleaned_data = cleaned_data.drop_duplicates()

# # print(cleaned_data.to_string())

# # output_path = "data/processed/cleaned_online_retail.csv"
# # cleaned_data.to_csv(output_path, index=False)

# # print(f"\nData cleaned successfully! Saved to: {output_path}")
# # print(f"Remaining rows: {len(cleaned_data)}")  

# df = pd.read_csv("data/processed/cleaned_online_retail.csv")
# df[""]
# revenue = df.groupby("InvoiceNo").agg(
#      StockCode = ("StockCode","")       
# )





from src.data_cleaning import data_cleaning
from src.sales_analysis import sales_analysis


# -----------------------------------
# MAIN FUNCTION
# -----------------------------------

def main():

    print("\n===================================")
    print("RETAIL SALES ANALYTICS PROJECT")
    print("===================================")

    # Stage 1: Data Cleaning
    print("\nSTAGE 1: DATA CLEANING")

    data_cleaning()   

    # Stage 2: Sales Analysis
    print("\nSTAGE 2: SALES PERFORMANCE ANALYSIS")

    sales_analysis()

    print("\n===================================")
    print("PROJECT COMPLETED SUCCESSFULLY!")
    print("===================================")


if __name__ == "__main__":
    main()
