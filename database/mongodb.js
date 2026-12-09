
// GraphShop - MongoDB Collection Validation

// 1. CUSTOMERS
const customersSchema = {
    $jsonSchema: {
        bsonType: "object",
        required: ["_id", "customer_unique_id", "city", "state"],
        properties: {
            _id: { bsonType: "string" },
            customer_unique_id: { bsonType: "string" },
            city: { bsonType: "string" },
            state: { bsonType: "string" },
            zip_code_prefix: { bsonType: ["string", "int", "null"] }
        }
    }
};

// 2. PRODUCTS
const productsSchema = {
    $jsonSchema: {
        bsonType: "object",
        required: ["_id", "attributes"],
        properties: {
            _id: { bsonType: "string" },
            category: { bsonType: ["string", "null"] },
            attributes: {
                bsonType: "object",
                properties: {
                    weight_g: { bsonType: ["double", "int", "long", "null"] },
                    length_cm: { bsonType: ["double", "int", "long", "null"] },
                    height_cm: { bsonType: ["double", "int", "long", "null"] },
                    width_cm: { bsonType: ["double", "int", "long", "null"] }
                }
            }
        }
    }
};

// 3. ORDERS
const ordersSchema = {
    $jsonSchema: {
        bsonType: "object",
        required: ["_id", "customer_unique_id", "status", "order_items", "payments"],
        properties: {
            _id: { bsonType: "string" },
            customer_id: { bsonType: "string" },
            customer_unique_id: { bsonType: "string" },
            status: { bsonType: "string" },
            order_purchase_timestamp: { bsonType: ["date", "string", "null"] },
            order_items: {
                bsonType: "array",
                items: {
                    bsonType: "object",
                    required: ["product_id", "seller_id", "price", "freight_value"],
                    properties: {
                        product_id: { bsonType: "string" },
                        seller_id: { bsonType: "string" },
                        price: { bsonType: ["double", "int", "long"] },
                        freight_value: { bsonType: ["double", "int", "long"] }
                    }
                }
            },
            payments: {
                bsonType: "array",
                items: {
                    bsonType: "object",
                    properties: {
                        payment_type: { bsonType: "string" },
                        payment_value: { bsonType: ["double", "int", "long"] },
                        payment_installments: { bsonType: ["int", "long"] }
                    }
                }
            }
        }
    }
};

// 4. REVIEWS
const reviewsSchema = {
    $jsonSchema: {
        bsonType: "object",
        required: ["review_id", "order_id", "review_score"],
        properties: {
            _id: { bsonType: "objectId" },
            review_id: { bsonType: "string" },
            order_id: { bsonType: "string" },
            review_score: { bsonType: "int", minimum: 1, maximum: 5 },
            review_comment_title: { bsonType: ["string", "null"] },
            review_comment_message: { bsonType: ["string", "null"] },
            review_creation_date: { bsonType: ["date", "string", "null"] },
            review_answer_timestamp: { bsonType: ["date", "string", "null"] }
        }
    }
};

print("GraphShop validation schemas defined successfully.");
