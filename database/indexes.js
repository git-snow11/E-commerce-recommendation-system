
// GraphShop - MongoDB Indexes

// 1. CUSTOMERS
// Find customers using their real customer identifier.
db.customers.createIndex(
    { customer_unique_id: 1 },
    { name: "idx_customer_unique_id" }
);

// 2. PRODUCTS
// Find products by category.
db.products.createIndex(
    { category: 1 },
    { name: "idx_product_category" }
);

// 3. ORDERS
// Find all orders belonging to a customer.
db.orders.createIndex(
    { customer_unique_id: 1 },
    { name: "idx_order_customer" }
);

// Filter orders by status.
db.orders.createIndex(
    { status: 1 },
    { name: "idx_order_status" }
);

// Search orders by purchase date.
db.orders.createIndex(
    { order_purchase_timestamp: -1 },
    { name: "idx_order_purchase_date" }
);

// Find orders containing a particular product.
db.orders.createIndex(
    { "order_items.product_id": 1 },
    { name: "idx_order_item_product" }
);

// 4. REVIEWS
// A review ID can appear more than once,
// but the combination of review_id and order_id must be unique.
db.reviews.createIndex(
    { review_id: 1, order_id: 1 },
    { unique: true, name: "idx_review_order_unique" }
);

// Find reviews belonging to an order.
db.reviews.createIndex(
    { order_id: 1 },
    { name: "idx_review_order" }
);

print("GraphShop indexes created successfully.");
