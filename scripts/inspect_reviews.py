
import pandas as pd

file = "data/raw/olist_order_reviews_dataset.csv"
df = pd.read_csv(file)

print("Total review records:", len(df))

print(
    "Duplicate review_id + order_id combinations:",
    df.duplicated(subset=["review_id", "order_id"]).sum()
)

print(
    "Unique review_id + order_id combinations:",
    df.drop_duplicates(
        subset=["review_id", "order_id"]
    ).shape[0]
)

print("\nReview score distribution:")
print(df["review_score"].value_counts().sort_index())

print("\nMissing review comments:")
print(df[["review_comment_title", "review_comment_message"]].isna().sum())
