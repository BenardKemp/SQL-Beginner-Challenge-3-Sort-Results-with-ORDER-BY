import sqlite3

def sort_results_with_order_by():
    # Connect to a local SQLite database (example.db)
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()

    # SQL query for Challenge #3
    query = "SELECT name, price, category FROM products ORDER BY price"

    cursor.execute(query)
    rows = cursor.fetchall()

    # Print results
    for row in rows:
        print(row)

    conn.close()


if __name__ == "__main__":
    sort_results_with_order_by()
