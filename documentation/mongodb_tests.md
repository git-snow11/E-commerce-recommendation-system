# GraphShop - MongoDB Tests and Performance Evaluation

## 1. Database Overview

The MongoDB database used for testing is `graphshop`.

| Collection | Documents |
|---|---:|
| customers | 99,441 |
| products | 32,951 |
| orders | 99,441 |
| reviews | 99,224 |
| **Total** | **331,057** |

## 2. MongoDB Queries

Eight MongoDB queries were prepared and tested to demonstrate:

1. Finding orders belonging to a customer.
2. Finding delivered orders.
3. Sorting orders by purchase date and retrieving the 10 most recent.
4. Finding products by category.
5. Finding orders containing a specific product.
6. Finding reviews with a score of 5.
7. Finding reviews associated with a specific order.
8. Finding customers from a specific state.

## 3. Aggregation Pipelines

Three aggregation pipelines were implemented.

### Pipeline 1: Repeat Customers

Groups orders by `customer_unique_id`, counts the orders and selects customers with more than one order.

Stages:
- `$group`
- `$match`
- `$sort`

### Pipeline 2: Average Review Score

Calculates the average review score and total number of reviews.

Stages:
- `$group`

### Pipeline 3: Best-Selling Products

Unwinds embedded order items, groups them by product, counts purchases, sorts the results and returns the top 10 products.

Stages:
- `$unwind`
- `$group`
- `$sort`
- `$limit`

## 4. Index Performance Tests

MongoDB Compass Explain Plan was used to evaluate query execution with and without indexes.

The `$natural` hint was used to force a collection scan for comparison.

### Test 1: Find Delivered Orders

**Query:**
```javascript
db.orders.find({ status: "delivered" })
```

**With index: `idx_order_status`**

| Metric | Result |
|---|---:|
| Execution plan | IXSCAN + FETCH |
| Documents returned | 96,478 |
| IXSCAN stage time | 141 ms |
| FETCH stage time | 230 ms |

**Without index: COLLSCAN**

| Metric | Result |
|---|---:|
| Execution plan | COLLSCAN |
| Documents returned | 96,478 |
| Execution time shown | 99 ms |
| Documents examined | 99,441 |

**Observation:**

The collection scan was faster in this particular test. This is because approximately 97% of the orders match the filter. When most documents match, scanning the collection can be more efficient than using an index and fetching documents individually.

### Test 2: Find Orders by Customer

**Query:**
```javascript
db.orders.find({
    customer_unique_id: "7c396fd4830fd04220f754e42b4e5bff"
})
```

**With index: `idx_order_customer`**

| Metric | Result |
|---|---:|
| Execution plan | IXSCAN + FETCH |
| Documents returned | 2 |
| Execution time shown | 0 ms |

**Without index: COLLSCAN**

| Metric | Result |
|---|---:|
| Execution plan | COLLSCAN |
| Documents returned | 2 |
| Execution time shown | 97 ms |
| Documents examined | 99,441 |

**Observation:**

The index allows MongoDB to locate the two matching orders without scanning the entire collection. The collection scan examined all 99,441 documents.

This demonstrates the benefit of indexes for selective queries.

## 5. General Performance Observations

- Indexes can reduce the number of documents examined.
- `IXSCAN` indicates that MongoDB is scanning an index.
- `COLLSCAN` indicates that MongoDB is scanning the collection.
- Indexes are particularly useful for selective queries.
- Indexes do not guarantee faster execution for queries that return a large percentage of the collection.
- Execution times can vary depending on caching and system conditions.

Note: The execution times shown are the values reported by MongoDB Compass for the respective stages or plans. They should not be interpreted as directly additive stage durations.

## 6. Conclusion

The tests demonstrate that MongoDB indexes improve query efficiency in selective searches, particularly when finding orders belonging to a specific customer.

The delivered-orders test also demonstrates that a collection scan can sometimes be faster when a query matches most documents.

The database therefore uses indexes according to the expected query patterns, balancing query performance and index maintenance costs.