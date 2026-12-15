
import sqlite3

# Connect to the database
def connect_db():

    conn = sqlite3.connect("brasscraft.db")

    return conn


# Create products table
def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            artisan_name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL
        )
    """)

    conn.commit()

    conn.close()


# Add a new product
def add_product(
    product_name,
    artisan_name,
    category,
    description,
    price
):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (
            product_name,
            artisan_name,
            category,
            description,
            price
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        product_name,
        artisan_name,
        category,
        description,
        price
    ))

    conn.commit()

    conn.close()


# Get all products
def get_products():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    return products
# Update an existing product
def update_product(
    product_id,
    product_name,
    artisan_name,
    category,
    description,
    price
):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET product_name = ?,
            artisan_name = ?,
            category = ?,
            description = ?,
            price = ?
        WHERE id = ?
    """, (
        product_name,
        artisan_name,
        category,
        description,
        price,
        product_id
    ))

    conn.commit()
    conn.close()


# Delete a product
def delete_product(product_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    conn.commit()
    conn.close()
