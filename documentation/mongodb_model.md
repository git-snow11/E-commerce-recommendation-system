# GraphShop - MongoDB Data Model

## 1. Database Overview

**Database name:** `graphshop`

The database contains four MongoDB collections:

| Collection | Number of Documents | Purpose |
|---|---:|---|
| customers | 99,441 | Store customer information |
| products | 32,951 | Store product information |
| orders | 99,441 | Store orders, items and payments |
| reviews | 99,224 | Store customer reviews |
| **Total** | **331,057** | |

The database is designed to support product analysis, customer behavior analysis and recommendation features.

## 2. Customers Collection

**Collection name:** `customers`

**Source:** `olist_customers_dataset.csv`

**Purpose:** Store customer information.

```javascript
{
    _id: "customer_id",
    customer_unique_id: "unique_customer_id",
    city: "sao paulo",
    state: "SP",
    zip_code_prefix: "01001"
}
```

**Important fields:**
- `_id`: Unique customer record identifier.
- `customer_unique_id`: Stable identifier used to recognize the same customer across different orders.
- `city`: Customer's city.
- `state`: Customer's state.
- `zip_code_prefix`: Customer's postal code prefix.

## 3. Products Collection

**Collection name:** `products`

**Source:** `olist_products_dataset.csv`

**Purpose:** Store product information and physical attributes.

```javascript
{
    _id: "product_id",
    category: "health_beauty",
    attributes: {
        weight_g: 500,
        length_cm: 20,
        height_cm: 10,
        width_cm: 15
    }
}
```

**Important fields:**
- `_id`: Unique product identifier.
- `category`: Product category, translated into English when a translation is available.
- `attributes`: Embedded object containing the physical characteristics of the product.

## 4. Orders Collection

**Collection name:** `orders`

**Sources:**
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_customers_dataset.csv`

**Purpose:** Store orders together with their associated items and payments.

```javascript
{
    _id: "order_id",
    customer_id: "customer_id",
    customer_unique_id: "unique_customer_id",
    status: "delivered",
    order_purchase_timestamp: "2017-10-02 10:56:33",

    order_items: [
        {
            order_item_id: 1,
            product_id: "product_id",
            seller_id: "seller_id",
            shipping_limit_date: "2017-10-06 11:07:15",
            price: 100,
            freight_value: 15
        }
    ],

    payments: [
        {
            payment_sequential: 1,
            payment_type: "credit_card",
            payment_value: 115,
            payment_installments: 1
        }
    ]
}
```

**Important fields:**
- `_id`: Unique order identifier.
- `customer_id`: Customer record associated with the order.
- `customer_unique_id`: Stable customer identifier.
- `status`: Current order status.
- `order_purchase_timestamp`: Order purchase date and time.
- `order_items`: Array containing the products purchased in the order.
- `payments`: Array containing the payment information.

## 5. Reviews Collection

**Collection name:** `reviews`

**Source:** `olist_order_reviews_dataset.csv`

**Purpose:** Store customer feedback associated with orders.

```javascript
{
    _id: ObjectId("..."),
    review_id: "review_id",
    order_id: "order_id",
    review_score: 5,
    review_comment_title: null,
    review_comment_message: "Excellent product!",
    review_creation_date: "2017-10-03 00:00:00",
    review_answer_timestamp: "2017-10-04 00:00:00"
}
```

**Important fields:**
- `_id`: MongoDB-generated unique ObjectId.
- `review_id`: Original review identifier from the dataset.
- `order_id`: Identifier of the associated order.
- `review_score`: Customer rating from 1 to 5.
- `review_comment_title`: Optional review title.
- `review_comment_message`: Optional review message.
- `review_creation_date`: Date when the review was created.
- `review_answer_timestamp`: Date when the review was answered.

**Important design decision:** The original dataset contains repeated `review_id` values associated with different orders. Therefore, the combination of `review_id` and `order_id` is used to uniquely identify a review record.

## 6. Relationships Between Collections

The main relationships are:

- One customer can have multiple orders, identified using `customer_unique_id`.
- Each order belongs to one customer record through `customer_id`.
- One order can contain multiple order items.
- Each order item references a product through `product_id`.
- Each order can contain multiple payment records.
- One order can have multiple reviews.
- Each review references its order through `order_id`.

**Relationship validation results:**

| Relationship check | Result |
|---|---:|
| Orders without a matching customer | 0 |
| Order items without a matching order | 0 |
| Order items without a matching product | 0 |
| Reviews without a matching order | 0 |
| Orders containing multiple items | 9,803 |
| Orders with multiple reviews | 547 |

## 7. Indexes

The following indexes were created to improve query performance.

| Collection | Indexed Field(s) | Index Name |
|---|---|---|
| customers | `customer_unique_id` | `idx_customer_unique_id` |
| products | `category` | `idx_product_category` |
| orders | `customer_unique_id` | `idx_order_customer` |
| orders | `status` | `idx_order_status` |
| orders | `order_purchase_timestamp` | `idx_order_purchase_date` |
| orders | `order_items.product_id` | `idx_order_item_product` |
| reviews | `review_id`, `order_id` | `idx_review_order_unique` |
| reviews | `order_id` | `idx_review_order` |

The compound index on `reviews` is unique and prevents duplicate combinations of `review_id` and `order_id`.

## 8. Validation Rules

MongoDB JSON Schema validation was configured for all four collections.

The validation rules ensure that:
- Required fields are present.
- Identifiers use the expected data types.
- Order items and payments are stored as arrays of objects.
- Product attributes contain numeric values or null.
- Review scores are integers between 1 and 5.
- Optional fields can contain null values.

**Validation configuration:**
- Validation level: `Strict`
- Validation action: `Error`

## 9. Important Design Decisions

1. **Embedding:** Order items and payments are embedded inside orders because they belong directly to an order and are commonly accessed together.

2. **Referencing:** Products and customers remain in separate collections to avoid unnecessary duplication.

3. **Customer identification:** `customer_id` identifies a customer record associated with an order, while `customer_unique_id` identifies the same customer across multiple orders.

4. **Reviews:** Reviews remain in a separate collection and reference orders through `order_id`.

5. **Missing values:** Missing optional values are represented as `null`.

6. **Date storage:** Timestamps are currently stored as strings in the format `YYYY-MM-DD HH:MM:SS`.

7. **Product categories:** Category names are translated into English when a translation is available.

---

**Conclusion**

The GraphShop MongoDB database uses four collections and a combination of embedded documents and references. This design keeps related order information together while maintaining separate customer, product and review data. Indexes and schema validation help improve query performance and maintain data consistency.