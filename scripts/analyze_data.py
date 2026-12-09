
import pandas as pd
import os

folder = "data/raw"

files = sorted(
    f for f in os.listdir(folder)
    if f.endswith(".csv")
)

primary_keys = {
    "olist_customers_dataset.csv": ["customer_id"],
    "olist_orders_dataset.csv": ["order_id"],
    "olist_order_items_dataset.csv": ["order_id", "order_item_id"],
    "olist_order_payments_dataset.csv": ["order_id", "payment_sequential"],
    "olist_order_reviews_dataset.csv": ["review_id"],
    "olist_products_dataset.csv": ["product_id"],
    "olist_sellers_dataset.csv": ["seller_id"],
}

for file in files:
    path = os.path.join(folder, file)
    df = pd.read_csv(path)

    print(f"\n{'=' * 55}")
    print(f"FILE: {file}")
    print(f"{'=' * 55}")

    print("Total rows:", len(df))

    print("\nMissing values by column:")
    missing = df.isna().sum()
    print(missing[missing > 0] if missing.any() else "None")

    print("\nDuplicate primary identifiers:")

    keys = primary_keys.get(file)

    if keys:
        duplicates = df.duplicated(subset=keys).sum()
        print(f"{keys}: {duplicates}")
    else:
        print("No primary key check defined.")

    print("\nFull duplicate rows:", df.duplicated().sum())
