
import os
import json
import pandas as pd

from bson import ObjectId
from bson.json_util import dumps


# --------------------------------------------------
# 1. PATHS
# --------------------------------------------------

PROJECT_DIR = r"D:\Desktop\bigdata_projet"
RAW_DIR = os.path.join(PROJECT_DIR, "data", "raw")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "data", "processed")

os.makedirs(OUTPUT_DIR, exist_ok=True)


# --------------------------------------------------
# 2. HELPER FUNCTIONS
# --------------------------------------------------

def clean_value(value):
    """Convert missing pandas values into JSON null."""
    if pd.isna(value):
        return None
    return value


def clean_number(value):
    """Convert numeric values into Python numbers."""
    if pd.isna(value):
        return None
    return float(value)


def clean_integer(value):
    """Convert numeric values into integers."""
    if pd.isna(value):
        return None
    return int(value)


def clean_date(value):
    """Convert timestamps into ISO strings."""
    if pd.isna(value):
        return None
    return str(value)


def save_jsonl(collection_name, documents):
    """Save documents as MongoDB-compatible Extended JSON."""
    output_path = os.path.join(
        OUTPUT_DIR, collection_name + ".json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        for document in documents:
            file.write(dumps(document) + "\n")

    print(f"{collection_name}: {len(documents)} documents saved.")


# --------------------------------------------------
# 3. LOAD CSV FILES
# --------------------------------------------------

print("Loading CSV files...")

customers_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_customers_dataset.csv"),
    dtype={"customer_zip_code_prefix": str}
)

products_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_products_dataset.csv")
)

orders_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_orders_dataset.csv")
)

items_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_order_items_dataset.csv")
)

payments_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_order_payments_dataset.csv")
)

reviews_df = pd.read_csv(
    os.path.join(RAW_DIR, "olist_order_reviews_dataset.csv")
)

translation_df = pd.read_csv(
    os.path.join(RAW_DIR, "product_category_name_translation.csv")
)

print("CSV files loaded successfully.")


# --------------------------------------------------
# 4. CREATE CUSTOMERS
# --------------------------------------------------

print("\nPreparing customers...")

customers = []

for _, row in customers_df.iterrows():

    zip_code = clean_value(row["customer_zip_code_prefix"])

    if zip_code is not None:
        zip_code = str(zip_code).zfill(5)

    document = {
        "_id": str(row["customer_id"]),
        "customer_unique_id": str(row["customer_unique_id"]),
        "city": str(row["customer_city"]),
        "state": str(row["customer_state"]),
        "zip_code_prefix": zip_code
    }

    customers.append(document)


# --------------------------------------------------
# 5. CREATE PRODUCTS
# --------------------------------------------------

print("Preparing products...")

category_translation = dict(
    zip(
        translation_df["product_category_name"],
        translation_df["product_category_name_english"]
    )
)

products = []

for _, row in products_df.iterrows():

    category = clean_value(row["product_category_name"])

    if category is not None:
        category = category_translation.get(category, category)

    document = {
        "_id": str(row["product_id"]),
        "category": category,
        "attributes": {
            "weight_g": clean_number(row["product_weight_g"]),
            "length_cm": clean_number(row["product_length_cm"]),
            "height_cm": clean_number(row["product_height_cm"]),
            "width_cm": clean_number(row["product_width_cm"])
        }
    }

    products.append(document)


# --------------------------------------------------
# 6. GROUP ORDER ITEMS BY ORDER
# --------------------------------------------------

print("Preparing order items...")

items_by_order = {}

for _, row in items_df.iterrows():

    order_id = str(row["order_id"])

    item = {
        "order_item_id": clean_integer(row["order_item_id"]),
        "product_id": str(row["product_id"]),
        "seller_id": str(row["seller_id"]),
        "shipping_limit_date": clean_date(row["shipping_limit_date"]),
        "price": clean_number(row["price"]),
        "freight_value": clean_number(row["freight_value"])
    }

    items_by_order.setdefault(order_id, []).append(item)


# --------------------------------------------------
# 7. GROUP PAYMENTS BY ORDER
# --------------------------------------------------

print("Preparing payments...")

payments_by_order = {}

for _, row in payments_df.iterrows():

    order_id = str(row["order_id"])

    payment = {
        "payment_sequential": clean_integer(row["payment_sequential"]),
        "payment_type": str(row["payment_type"]),
        "payment_value": clean_number(row["payment_value"]),
        "payment_installments": clean_integer(row["payment_installments"])
    }

    payments_by_order.setdefault(order_id, []).append(payment)


# --------------------------------------------------
# 8. CREATE ORDERS
# --------------------------------------------------

print("Preparing orders...")

customer_lookup = dict(
    zip(
        customers_df["customer_id"].astype(str),
        customers_df["customer_unique_id"].astype(str)
    )
)

orders = []

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for _, row in orders_df.iterrows():

    order_id = str(row["order_id"])
    customer_id = str(row["customer_id"])

    document = {
        "_id": order_id,
        "customer_id": customer_id,
        "customer_unique_id": customer_lookup[customer_id],
        "status": str(row["order_status"]),

        "order_items": items_by_order.get(order_id, []),
        "payments": payments_by_order.get(order_id, [])
    }

    for column in date_columns:
        document[column] = clean_date(row[column])

    orders.append(document)


# --------------------------------------------------
# 9. CREATE REVIEWS
# --------------------------------------------------

print("Preparing reviews...")

reviews = []

for _, row in reviews_df.iterrows():

    document = {
        "_id": ObjectId(),
        "review_id": str(row["review_id"]),
        "order_id": str(row["order_id"]),
        "review_score": clean_integer(row["review_score"]),
        "review_comment_title": clean_value(row["review_comment_title"]),
        "review_comment_message": clean_value(row["review_comment_message"]),
        "review_creation_date": clean_date(row["review_creation_date"]),
        "review_answer_timestamp": clean_date(row["review_answer_timestamp"])
    }

    reviews.append(document)


# --------------------------------------------------
# 10. EXPORT FOUR COLLECTIONS
# --------------------------------------------------

print("\nExporting JSON files...")

save_jsonl("customers", customers)
save_jsonl("products", products)
save_jsonl("orders", orders)
save_jsonl("reviews", reviews)


# --------------------------------------------------
# 11. FINAL SUMMARY
# --------------------------------------------------

print("\n========== IMPORT FILES READY ==========")

print("Customers:", len(customers))
print("Products:", len(products))
print("Orders:", len(orders))
print("Reviews:", len(reviews))

print("\nOutput folder:", OUTPUT_DIR)

print("\nAll four JSON files were generated successfully!")
