# SQL Beginner Challenge #3: Sort Results with ORDER BY

**Difficulty:** Beginner  
**Estimated time:** 5–10 minutes  
**Concepts:** `ORDER BY`, sorting results, ascending vs descending  

This challenge introduces how to control the order of query results using the `ORDER BY` clause.

---

## 🧠 The Problem

You’re working with the same `products` table as before.

This time, the product manager wants the product list **sorted by price**, from the **cheapest to the most expensive**.

SQL does not guarantee any default ordering, so you must explicitly define how the results should be sorted.

---

## 📊 Table Schema

### `products`

| Column Name | Type      | Description |
|------------|-----------|-------------|
| product_id | INTEGER   | Unique product ID |
| name       | TEXT      | Product name |
| category   | TEXT      | Product category |
| price      | DECIMAL   | Product price |
| stock_qty | INTEGER   | Units in stock |
| created_at | TIMESTAMP | Creation timestamp |

---

## 🧪 Sample Data

| product_id | name                 | category     | price  | stock_qty |
|-----------:|----------------------|--------------|-------:|----------:|
| 101 | Wireless Mouse      | Accessories | 24.99 | 120 |
| 102 | Mechanical Keyboard | Accessories | 89.00 | 45  |
| 103 | 27-inch Monitor     | Displays    | 229.99| 18  |
| 104 | USB-C Hub           | Accessories | 34.50 | 70  |
| 105 | Laptop Stand        | Workspace   | 39.99 | 32  |

---

## ✅ Requirements

Your query must:

- Return the following columns:
  - `name`
  - `price`
  - `category`
- Sort results by `price` from lowest to highest
- Use the `ORDER BY` clause
- Not use `SELECT *`

---

## ✍️ Your Task

Write a SQL query that fulfills the requirements.

```sql
-- Write your query here

