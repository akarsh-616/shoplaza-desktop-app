import sqlite3

DB_NAME = "shoplaza.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():

    conn = get_connection()
    cur = conn.cursor()

    # Users Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT
    )
    """)

    # Products Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        gsm INTEGER,
        ply TEXT,
        moq INTEGER,
        price REAL,
        stock INTEGER
    )
    """)

    # Orders Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id TEXT UNIQUE,
        customer_name TEXT,
        product_name TEXT,
        quantity INTEGER,
        status TEXT
    )
    """)

    # Quotations Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS quotations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT,
        product_name TEXT,
        quantity INTEGER,
        country TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_demo_products():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM products")

    count = cur.fetchone()[0]

    if count == 0:

        products = [

            ("Facial Tissue Box", 32, "2 Ply", 10000, 80, 500),

            ("Toilet Tissue Roll", 30, "2 Ply", 10000, 45, 1000),

            ("Premium Toilet Roll", 35, "3 Ply", 10000, 70, 700),

            ("Paper Napkins", 31, "2 Ply", 10000, 60, 1200),

            ("Kitchen Roll", 35, "2 Ply", 5000, 120, 400),

            ("Jumbo Tissue Roll", 38, "3 Ply", 2000, 350, 150)
        ]

        cur.executemany("""
        INSERT INTO products
        (name, gsm, ply, moq, price, stock)
        VALUES (?, ?, ?, ?, ?, ?)
        """, products)

    conn.commit()
    conn.close()


def insert_demo_orders():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM orders")

    count = cur.fetchone()[0]

    if count == 0:

        orders = [

            ("ORD001", "John Smith",
             "Facial Tissue Box", 100,
             "Shipped"),

            ("ORD002", "Sarah Johnson",
             "Kitchen Roll", 50,
             "Processing"),

            ("ORD003", "David Brown",
             "Jumbo Tissue Roll", 20,
             "Delivered")
        ]

        cur.executemany("""
        INSERT INTO orders
        (order_id, customer_name,
         product_name, quantity, status)
        VALUES (?, ?, ?, ?, ?)
        """, orders)

    conn.commit()
    conn.close()


if __name__ == "__main__":

    create_tables()

    insert_demo_products()

    insert_demo_orders()

    print("Database Created Successfully!")