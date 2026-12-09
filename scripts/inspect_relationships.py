
import pandas as pd

folder = "data/raw"

orders = pd.read_csv(f"{folder}/olist_orders_dataset.csv")
reviews = pd.read_csv(f"{folder}/olist_order_reviews_dataset.csv")
items = pd.read_csv(f"{folder}/olist_order_items_dataset.csv")
customers = pd.read_csv(f"{folder}/olist_customers_dataset.csv")
products = pd.read_csv(f"{folder}/olist_products_dataset.csv")

# Number of products in each order
items_per_order = items.groupby("order_id").size()

# Number of reviews for each order
reviews_per_order = reviews.groupby("order_id").size()

print("========== RELATIONSHIP ANALYSIS ==========")

print("\nORDERS")
print("Total orders:", len(orders))
print("Unique customers with orders:", orders["customer_id"].nunique())

print("\nORDER ITEMS")
print("Total order items:", len(items))
print("Orders containing multiple items:", (items_per_order > 1).sum())
print("Maximum items in one order:", items_per_order.max())

print("\nREVIEWS")
print("Total reviews:", len(reviews))
print("Orders with multiple reviews:", (reviews_per_order > 1).sum())
print("Maximum reviews for one order:", reviews_per_order.max())

print("\nRELATIONSHIP CHECKS")
print(
    "Reviews without a matching order:",
    (~reviews["order_id"].isin(orders["order_id"])).sum()
)
print(
    "Order items without a matching order:",
    (~items["order_id"].isin(orders["order_id"])).sum()
)
print(
    "Orders without a matching customer:",
    (~orders["customer_id"].isin(customers["customer_id"])).sum()
)
print(
    "Order items without a matching product:",
    (~items["product_id"].isin(products["product_id"])).sum()
)

print("\n========== END ==========")
