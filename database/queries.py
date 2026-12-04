table_products = """
    CREATE TABLE IF NOT EXISTS product (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price INTEGER NOT NULL,
        description TEXT NOT NULL
    )
"""
insert_product = "INSERT INTO products (name, price, description, photo) VALUES (?, ?, ?, ?)"