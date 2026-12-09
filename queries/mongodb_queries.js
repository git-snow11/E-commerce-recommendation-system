
// GraphShop - 8 MongoDB Queries

// QUERY 1: Find all orders belonging to a customer
db.orders.find({
    customer_unique_id: "7c396fd4830fd04220f754e42b4e5bff"
});

// QUERY 2: Find all delivered orders
db.orders.find({
    status: "delivered"
});

// QUERY 3: Find the 10 most recent orders
db.orders.find()
    .sort({ order_purchase_timestamp: -1 })
    .limit(10);

// QUERY 4: Find products belonging to a category
db.products.find({
    category: "bed_bath_table"
});

// QUERY 5: Find all orders containing a specific product
db.orders.find({
    "order_items.product_id": "87285b34884572647811a353c7ac498a"
});

// QUERY 6: Find all reviews with a score of 5
db.reviews.find({
    review_score: 5
});

// QUERY 7: Find all reviews associated with a specific order
db.reviews.find({
    order_id: "e481f51cbdc54678b7cc49136f2d6af7"
});

// QUERY 8: Find customers from a specific state
db.customers.find({
    state: "SP"
});

// ==========================================
// GRAPHSHOP - 3 AGGREGATION PIPELINES
// ==========================================

// PIPELINE 1: Find customers who made more than one order
db.orders.aggregate([
    {
        $group: {
            _id: "$customer_unique_id",
            total_orders: { $sum: 1 }
        }
    },
    {
        $match: {
            total_orders: { $gt: 1 }
        }
    },
    {
        $sort: {
            total_orders: -1
        }
    }
]);

// PIPELINE 2: Calculate the average review score
db.reviews.aggregate([
    {
        $group: {
            _id: null,
            average_score: { $avg: "$review_score" },
            total_reviews: { $sum: 1 }
        }
    }
]);

// PIPELINE 3: Find the best-selling products by number of items sold
db.orders.aggregate([
    {
        $unwind: "$order_items"
    },
    {
        $group: {
            _id: "$order_items.product_id",
            total_sold: { $sum: 1 }
        }
    },
    {
        $sort: {
            total_sold: -1
        }
    },
    {
        $limit: 10
    }
]);
