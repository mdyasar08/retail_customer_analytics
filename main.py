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
