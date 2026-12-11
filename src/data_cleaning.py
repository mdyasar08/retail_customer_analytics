
import os
import pandas as pd


# -----------------------------------------
# 1. FILE PATHS
# -----------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "data", "raw", "online_retail.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "data", "processed")

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR, "online_retail_cleaned.csv"
)


# -----------------------------------------
# 2. LOAD DATA
# -----------------------------------------

def load_data():

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    print("\nOriginal Dataset:")
    print(df.head())

    print("\nOriginal Shape:", df.shape)

    return df


# -----------------------------------------
# 3. CLEAN DATA
# -----------------------------------------

def clean_data(df):

    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert columns into correct data types
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    # Remove rows with missing essential values
    df = df.dropna(
        subset=[
            "InvoiceNo",
            "StockCode",
            "Description",
            "InvoiceDate",
            "Quantity",
            "UnitPrice",
            "Country"
        ]
    )

    # Remove cancelled invoices
    df = df[
        ~df["InvoiceNo"].astype(str).str.startswith("C")
    ]

    # Keep only valid sales quantities and prices
    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    # Remove rows with missing customer ID
    # only if needed later for customer analysis.
    # For Stage 2, sales analysis does not require it.

    df["Quantity"] = df["Quantity"].astype(int)

    # Reset index
    df = df.reset_index(drop=True)

    print("\nCleaned Dataset:")
    print(df.head())

    print("\nCleaned Shape:", df.shape)

    return df


# -----------------------------------------
# 4. SAVE CLEANED DATA
# -----------------------------------------

def save_cleaned_data(df):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaned data saved successfully!")
    print("File:", OUTPUT_FILE)


# -----------------------------------------
# 5. MAIN FUNCTION
# -----------------------------------------

def data_cleaning():

    df = load_data()

    cleaned_df = clean_data(df)

    save_cleaned_data(cleaned_df)

    return cleaned_df


if __name__ == "__main__":
    data_cleaning()
